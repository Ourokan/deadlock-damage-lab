"""data/scripts/fetch_builds.py against a stand-in for the Deadlock API's bulk metadata endpoint."""
import contextlib
import datetime
import gzip
import io
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(ROOT, "data", "scripts"))
import fetch_builds as F  # noqa: E402

DAY = datetime.date(2026, 12, 13)
T0 = int(datetime.datetime(2026, 12, 13, tzinfo=datetime.timezone.utc).timestamp())
UPG, ABIL = 100, 200


def match(mid, t, badge=95):
    m = {"match_id": mid, "start_time": t, "duration_s": 1800, "players": [
        {"account_id": 0 if s in (3, 4) else 1000 + s, "player_slot": s, "hero_id": 1 + s, "won": s < 6,
         "net_worth": 30000 + s, "player_level": 30,
         "items": [{"item_id": UPG, "game_time_s": 60, "sold_time_s": 900}, {"item_id": UPG, "game_time_s": 950},
                   {"item_id": ABIL, "game_time_s": 5, "sold_time_s": 0}, {"item_id": 999, "game_time_s": 7}]}
        for s in range(12)]}
    if badge is not None:   # the API leaves null fields out
        m["average_badge"] = badge
    return m


class FakeApi(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        q = {k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).items()}
        a, b = int(q["min_unix_timestamp"]), int(q["max_unix_timestamp"])
        s = self.server
        s.asked.append((a, b, q))
        code, headers, body = s.answer(a, b)
        data = json.dumps(body).encode()
        self.send_response(code)
        for k, v in headers.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class FetchBuilds(unittest.TestCase):
    def setUp(self):
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), FakeApi)
        self.srv.asked = []
        self.matches = [match(1 + h, T0 + 3600 * h + 10) for h in range(24)]
        self.srv.answer = self.serve
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.server_close)
        self.addCleanup(self.srv.shutdown)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = tmp.name
        self.slept = []
        for p in (mock.patch.object(F, "API", f"http://127.0.0.1:{self.srv.server_port}/v1/matches/metadata"),
                  mock.patch.object(F.time, "sleep", self.slept.append),
                  mock.patch.dict(os.environ, {"no_proxy": "127.0.0.1", "NO_PROXY": "127.0.0.1"})):
            p.start()
            self.addCleanup(p.stop)

    def serve(self, a, b):
        ms = [m for m in self.matches if a <= m["start_time"] <= b]
        return (200, {}, ms) if ms else (404, {}, {"error": "No matches found"})

    def fetch(self, deadline=0):
        with contextlib.redirect_stdout(io.StringIO()):
            return F.fetch_day(F.Api(0, deadline), self.out, DAY, {UPG}, {ABIL})

    def rows(self):
        with gzip.open(os.path.join(self.out, f"{DAY}.jsonl.gz"), "rt") as f:
            return [json.loads(x) for x in f]

    def test_day_file(self):
        self.matches += [match(90, T0 - 1), match(91, T0 + 86400), match(92, T0 + 50, badge=None)]
        self.assertEqual(self.fetch(), 24 * 12)
        rows = self.rows()
        self.assertEqual({r["match_id"] for r in rows}, set(range(1, 25)))   # this day's ranked matches only
        self.assertEqual(rows[0], {"match_id": 1, "account_id": 1000, "hero_id": 1, "won": True, "net_worth": 30000,
                                   "badge": 95, "duration_s": 1800, "level": 30, "final_items": [UPG],
                                   "purchases": [[UPG, 60, 900], [UPG, 950, 0]], "ability_points": [[ABIL, 5]]})
        # both opted-out players (account 0) stay: item_win_edge.process drops matches without 12 players
        self.assertEqual([r["account_id"] for r in rows[:12] if r["account_id"] < 0], [-4, -5])
        q = self.srv.asked[0][2]
        self.assertEqual((q["game_mode"], q["match_mode"], q["include_player_items"]), ("normal", "ranked", "true"))
        self.assertEqual(self.fetch(), -1)   # already there: skipped

    def test_timeout_halves_the_window(self):
        self.srv.answer = lambda a, b: (504, {}, {}) if b - a >= 900 else self.serve(a, b)
        self.assertEqual(self.fetch(), 24 * 12)
        asked = [x[:2] for x in self.srv.asked]
        self.assertEqual(len(asked), len(set(asked)))   # no window that timed out is sent again
        self.assertEqual(sum(b - a + 1 for a, b in asked if b - a < 900), 86400)   # and the day is covered once

    def test_full_answer_halves_the_window(self):
        self.matches = [match(i, T0 + 60 * i) for i in range(50)]
        with mock.patch.object(F, "MATCH_CAP", 20):
            self.srv.answer = lambda a, b: (200, {}, self.serve(a, b)[2][:20]) if self.serve(a, b)[0] == 200 else (404, {}, {})
            self.assertEqual(self.fetch(), 50 * 12)

    def test_waits_as_long_as_told(self):
        left = [(403, "3599"), (429, "40"), (503, "5")]
        self.srv.answer = lambda a, b: (left[0][0], {"Retry-After": left.pop(0)[1]}, {}) if left else self.serve(a, b)
        self.assertEqual(self.fetch(), 24 * 12)
        self.assertEqual([s for s in self.slept if s], [3600, 41, 6])

    def test_stops_before_the_deadline(self):
        self.srv.answer = lambda a, b: (403, {"Retry-After": "3599"}, {})
        with self.assertRaises(F.OutOfTime):
            self.fetch(deadline=F.time.time() + 1800)
        self.assertFalse(os.path.exists(os.path.join(self.out, f"{DAY}.jsonl.gz")))

    def test_outage_fails_without_a_day_file(self):
        for code in (400, 500, 504):
            self.srv.answer = lambda a, b: (code, {}, {})
            with self.subTest(code), self.assertRaises(Exception):
                self.fetch()
        self.matches = []
        self.srv.answer = self.serve
        with self.assertRaises(RuntimeError):   # a day without a single ranked match is an API gap
            self.fetch()
        self.assertEqual([f for f in os.listdir(self.out) if f.endswith(".gz")], [])


if __name__ == "__main__":
    unittest.main()
