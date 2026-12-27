"""Weekly drift check: is the sim still as close to real Phantom+ games as when it was last tuned?

The damage audit (scripts/damage_audit.py) on a fresh sample of last week's Phantom+ matches, compared with the
audit stored as the baseline (validation/drift/baseline.json, written with --set-baseline after a retune). The game's
hotfixes and the API's damage labels change under the sim between tunings: by December 2026 the audit had drifted
0.021 -> 0.036 on Nov 28 / Nov 30 hotfixes and an API label change nobody had noticed for a month
(validation/README.md "December label change").

Flags (any one makes the check report drift):
- the players-weighted mix distance or per-fifth distance above the baseline by more than MEAN_SLACK (absolute)
  and MEAN_RATIO (relative);
- a hero with at least HERO_MIN players whose per-fifth distance rose by more than HERO_SLACK and HERO_RATIO;
- the sample books damage amps differently from the baseline's (engine.AMP_BOOKING);
- any damage label alert of the audit (unknown API labels, sources only one side books: damage_audit.label_alerts).

Writes validation/drift/latest.md and .json, appends a line to validation/drift/history.csv, and with GITHUB_OUTPUT
set writes drift=yes|no (the workflow .github/workflows/drift-check.yml opens an issue on yes).

usage: python3 scripts/drift_check.py [--sample PATH | --fetch DAYS] [--matches N] [--workers N] [--set-baseline]
"""
import argparse
import csv
import datetime
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DIR = os.path.join(ROOT, "validation", "drift")
BASELINE = os.path.join(DIR, "baseline.json")
MEAN_SLACK, MEAN_RATIO = 0.005, 1.25
HERO_MIN, HERO_SLACK, HERO_RATIO = 60, 0.03, 1.5


def run_audit(sample, workers, out):
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "damage_audit.py"), sample, "1000000000",
                    str(workers)], cwd=ROOT, check=True, env=dict(os.environ, AUDIT_OUT=out))
    with open(out + ".json") as fh:
        return json.load(fh)


def summary(audit):
    m = audit["meta"]
    return {"sample": m["sample"], "matches": m["matches"], "player_matches": m["player_matches"],
            "amp_booking": m.get("amp_booking"), "mix": m["mix_distance_mean"], "phase": m.get("phase_distance_mean"),
            "heroes": {h: {"players": v["players"], "mix": v["mix_distance"], "phase": v.get("phase_distance")}
                       for h, v in audit["heroes"].items()}}


def compare(now, base):
    flags = []
    if now.get("amp_booking") != base.get("amp_booking"):   # the API changed how it books damage amps again
        flags.append(f"damage amps booked {now.get('amp_booking')} (baseline {base.get('amp_booking')}): the API "
                     "changed its damage labels; re-audit and set a new baseline")
    for k, name in (("mix", "whole-match mix distance"), ("phase", "per-fifth distance")):
        a, b = now.get(k), base.get(k)
        if a is not None and b and a > b + MEAN_SLACK and a > b * MEAN_RATIO:
            flags.append(f"{name} {b:.4f} -> {a:.4f}")
    for h, v in sorted(now["heroes"].items(), key=lambda x: -(x[1]["phase"] or 0)):
        b = base["heroes"].get(h)
        if v["players"] < HERO_MIN or not b or v["phase"] is None or b.get("phase") is None:
            continue
        if v["phase"] > b["phase"] + HERO_SLACK and v["phase"] > b["phase"] * HERO_RATIO:
            flags.append(f"{h}: per-fifth distance {b['phase']:.3f} -> {v['phase']:.3f} ({v['players']} players)")
    return flags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", default="")
    ap.add_argument("--fetch", type=int, default=7, help="days of Phantom+ matches to fetch when no --sample")
    ap.add_argument("--matches", type=int, default=2000)
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--set-baseline", action="store_true", help="store this audit as the baseline")
    a = ap.parse_args()
    os.makedirs(DIR, exist_ok=True)
    tmp = tempfile.mkdtemp()
    sample = a.sample
    if not sample:
        sample = os.path.join(tmp, "drift_sample.jsonl.gz")
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "fetch_validation.py"), "--api", "91",
                        str(a.fetch), sample, str(a.matches)], cwd=ROOT, check=True)
    audit = run_audit(sample, a.workers, os.path.join(tmp, "audit"))
    now = summary(audit)
    now["date"] = datetime.date.today().isoformat()
    if a.set_baseline or not os.path.exists(BASELINE):
        json.dump(now, open(BASELINE, "w"), indent=1)
        print("baseline written:", BASELINE)
    base = json.load(open(BASELINE))
    flags = compare(now, base)
    alerts = [x["text"] for x in audit["meta"].get("label_alerts") or []]
    drift = bool(flags or alerts)

    L_ = [f"# Drift check {now['date']}", "",
          f"{now['matches']} Phantom+ matches ({now['player_matches']} player-matches, {now['sample']}), damage amps "
          f"booked {now['amp_booking']}. Baseline {base.get('date')} ({base['sample']}).", "",
          f"Whole-match mix distance {base['mix']:.4f} -> {now['mix']:.4f}; per fifth "
          f"{(base.get('phase') or 0):.4f} -> {(now.get('phase') or 0):.4f}.", "",
          "**Drift: " + ("yes**" if drift else "no**"), ""]
    if flags:
        L_ += ["## Over the thresholds", ""] + [f"- {f}" for f in flags] + [""]
    if alerts:
        L_ += ["## Damage label alerts", "", "The API or a hotfix may have renamed or folded a damage source, or the "
               "sim misses one (scripts/damage_audit.py label_alerts).", ""] + [f"- {x}" for x in alerts] + [""]
    L_ += ["## Heroes furthest off (per fifth)", "", "| Hero | players | per fifth now | baseline |", "|---|---|---|---|"]
    rows = sorted(((h, v) for h, v in now["heroes"].items() if v["players"] >= HERO_MIN and v["phase"] is not None),
                  key=lambda x: -x[1]["phase"])
    for h, v in rows[:15]:
        b = (base["heroes"].get(h) or {}).get("phase")
        L_.append(f"| {h} | {v['players']} | {v['phase']:.3f} | {'-' if b is None else f'{b:.3f}'} |")
    md = "\n".join(L_) + "\n"
    open(os.path.join(DIR, "latest.md"), "w").write(md)
    json.dump({"now": now, "flags": flags, "label_alerts": alerts, "drift": drift},
              open(os.path.join(DIR, "latest.json"), "w"), indent=1)
    hist = os.path.join(DIR, "history.csv")
    new = not os.path.exists(hist)
    with open(hist, "a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["date", "matches", "mix", "phase", "flags", "label_alerts", "drift"])
        w.writerow([now["date"], now["matches"], now["mix"], now.get("phase"), len(flags), len(alerts), int(drift)])
    print(md)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write(f"drift={'yes' if drift else 'no'}\n")


if __name__ == "__main__":
    main()
