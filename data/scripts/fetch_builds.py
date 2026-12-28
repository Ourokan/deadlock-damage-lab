"""Pull real player builds (ranked) from the Deadlock API, one gzipped JSONL file per UTC day.

usage: python3 fetch_builds.py OUT_DIR SHOP_ITEMS_RAW_JSON END_DAY [--start DAY] [--max-days N]
                               [--interval SECONDS] [--deadline-min MINUTES]

Days run from --start (default: patch_start in data/patch.json) to END_DAY, keeping only the newest --max-days.
Days already in OUT_DIR are skipped, so it resumes. With --deadline-min the script stops before starting a request it
can't finish in time and exits with code 3 (finished days are kept).

Uses the bulk metadata endpoint (/v1/matches/metadata), an hour of ranked matches at a time. The deprecated /v1/sql
this used before stops a query after 45 s, which 6 hours of item lists no longer fit in (every rerun from 2026-12-20
on failed), and since 2026-12-27 blocks a client for an hour after 5 timeouts. So a window that times out is halved,
never sent again as it was, and Retry-After is honoured.
"""
import argparse, datetime, gzip, json, os, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import patch_state  # noqa: E402

API = "https://api.deadlock-api.com/v1/matches/metadata"
UA = {"User-Agent": "deadlock-build-sim/0.1 (research)"}
MATCH_CAP = 10000   # most matches the endpoint returns at once; a busy hour has ~1000 ranked ones
WINDOW_S = 3600
MIN_WINDOW_S = 225  # an hour halved 4 times
TRIES = 8


class OutOfTime(Exception):
    pass


class TooBig(Exception):
    """The API timed out on this window."""


class Api:
    def __init__(self, interval, deadline):
        self.interval, self.deadline, self.last = interval, deadline, 0.0

    def wait(self, seconds):
        if self.deadline and time.time() + seconds + 300 > self.deadline:  # 300 s: room for the request itself
            raise OutOfTime
        time.sleep(seconds)

    def get(self, a, b):
        """Ranked matches that started in [a, b), Unix seconds, with every player's items."""
        url = API + "?" + urllib.parse.urlencode({
            "min_unix_timestamp": a, "max_unix_timestamp": b - 1, "game_mode": "normal", "match_mode": "ranked",
            "include_info": "true", "include_player_items": "true",
            "extra_player_columns": "won,net_worth,player_level", "order_by": "match_id", "limit": MATCH_CAP})
        for i in range(TRIES):
            self.wait(max(0.0, self.last + self.interval - time.time()))
            self.last = time.time()
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                    return json.load(r)
            except urllib.error.HTTPError as e:
                if e.code == 404:   # "No matches found"
                    return []
                print("retry", i, e, flush=True)
                if e.code == 504 and b - a > MIN_WINDOW_S:
                    raise TooBig from None
                if e.code == 400:   # the request itself is wrong: asking again can't help
                    raise
                after = e.headers.get("Retry-After") or ""
                self.wait(int(after) + 1 if after.isdigit() else 30 * (i + 1))
            except Exception as e:  # noqa: BLE001 - connection drops, a body cut short
                print("retry", i, e, flush=True)
                self.wait(30 * (i + 1))
        raise RuntimeError(url)


def window(api, a, b):
    try:
        ms = api.get(a, b)
        if len(ms) < MATCH_CAP:
            return ms
        why = "match cap hit"
    except TooBig:
        why = "timed out"
    if b - a <= MIN_WINDOW_S:
        raise RuntimeError(f"{why} on {b - a} s of matches from {a}")
    print(f"{why} on {b - a} s of matches from {a}: halved", flush=True)
    mid = (a + b) // 2
    return window(api, a, mid) + window(api, mid, b)


def rows_of(m, upg, abil):
    """One output row per player of a match."""
    for p in m["players"]:
        items = [(x["item_id"], x["game_time_s"], x.get("sold_time_s") or 0) for x in p.get("items") or []]
        buys = [x for x in items if x[0] in upg]
        yield {"match_id": m["match_id"],
               # players who opted out of tracking all come as account 0: a stand-in id per slot keeps them apart
               "account_id": p["account_id"] or -1 - p["player_slot"], "hero_id": p["hero_id"], "won": p["won"],
               "net_worth": p["net_worth"], "badge": m["average_badge"], "duration_s": m["duration_s"],
               "level": p["player_level"], "final_items": [i for i, t, s in buys if not s], "purchases": buys,
               "ability_points": [(i, t) for i, t, s in items if i in abil]}


def fetch_day(api, out, d, upg, abil):
    fn = os.path.join(out, f"{d}.jsonl.gz")
    if os.path.exists(fn):
        return -1
    start = int(datetime.datetime.combine(d, datetime.time(), datetime.timezone.utc).timestamp())
    tmp = fn + ".tmp"
    seen = set()
    with gzip.open(tmp, "wt") as f:
        for a in range(start, start + 86400, WINDOW_S):
            for m in window(api, a, a + WINDOW_S):
                if m.get("average_badge") is None:
                    continue
                for r in rows_of(m, upg, abil):
                    if (r["match_id"], r["account_id"]) in seen:
                        continue
                    seen.add((r["match_id"], r["account_id"]))
                    f.write(json.dumps(r, separators=(",", ":")) + "\n")
    if not seen:
        raise RuntimeError(f"no ranked matches on {d}")
    os.replace(tmp, fn)
    return len(seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("items", help="raw items dump (data/game/raw/items.json)")
    ap.add_argument("end", help="last UTC day to fetch, YYYY-MM-DD")
    ap.add_argument("--start", default=None)
    ap.add_argument("--max-days", type=int, default=0)
    ap.add_argument("--interval", type=float, default=2.0)
    ap.add_argument("--deadline-min", type=float, default=0)
    a = ap.parse_args()
    items = json.load(open(a.items))
    upg = {x["id"] for x in items if x.get("type") == "upgrade"}
    abil = {x["id"] for x in items if x.get("type") == "ability"}
    start = patch_state.day(a.start or patch_state.load()["patch_start"])
    end = patch_state.day(a.end)
    days = [start + datetime.timedelta(days=i) for i in range((end - start).days + 1)]
    if a.max_days:
        days = days[-a.max_days:]
    os.makedirs(a.out, exist_ok=True)
    api = Api(a.interval, time.time() + 60 * a.deadline_min if a.deadline_min else 0)
    try:
        for d in days:
            print(d, fetch_day(api, a.out, d, upg, abil), flush=True)
    except OutOfTime:
        print("out of time; finished days are kept, run again to continue", flush=True)
        sys.exit(3)


if __name__ == "__main__":
    main()
