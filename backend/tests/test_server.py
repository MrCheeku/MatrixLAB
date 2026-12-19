import json
import threading
import unittest
import urllib.error
import urllib.request

from resilient import AllModelsFailed
from server import RateLimiter, make_server


class Api(unittest.TestCase):
    explain = None

    @classmethod
    def setUpClass(cls):
        cls.srv = make_server("127.0.0.1", 0, explain=cls.explain, limiter=RateLimiter(limit=2))
        cls.base = "http://127.0.0.1:%d" % cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def call(self, path, body=None, ctype="application/json", raw=None):
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        req = urllib.request.Request(self.base + path, data=data, headers={"Content-Type": ctype} if data else {})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read()) if "json" in r.headers["Content-Type"] else r.read()
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())


class Compute(Api):
    def test_health_and_ops(self):
        self.assertEqual(self.call("/api/health")[1], {"ok": True, "explain": False})
        self.assertIn("inv", self.call("/api/ops")[1]["ops"])

    def test_compute(self):
        s, b = self.call("/api/compute", {"op": "det", "A": [["2", "1", "0"], ["1", "3", "1"], ["0", "1", "4"]]})
        self.assertEqual((s, b["value"], b["ok"]), (200, "18", True))

    def test_errors(self):
        self.assertEqual(self.call("/api/compute", {"op": "inv", "A": [[1, 2], [2, 4]]})[0], 400)
        self.assertEqual(self.call("/api/compute", raw=b"{nope")[0], 400)
        self.assertEqual(self.call("/api/compute", raw=b"[1]")[0], 400)
        self.assertEqual(self.call("/api/compute", {"op": "T", "A": [[1]]}, ctype="text/plain")[0], 415)
        self.assertEqual(self.call("/api/compute", raw=b"x" * 70000)[0], 413)
        self.assertEqual(self.call("/api/nope", {"a": 1})[0], 404)

    def test_explain_not_configured(self):
        self.assertEqual(self.call("/api/explain", {"op": "T", "A": [[1]]})[0], 503)

    def test_serves_page(self):
        s, b = self.call("/")
        self.assertEqual(s, 200)
        self.assertIn(b"MatrixLAB", b)


class Explain(Api):
    explain = staticmethod(lambda prompt: ("model-a", "  It swaps rows and columns.  "))

    def test_explain_returns_exact_result_and_text(self):
        s, b = self.call("/api/explain", {"op": "T", "A": [[1, 2]]})
        self.assertEqual((s, b["result"], b["explanation"], b["model"]), (200, [["1"], ["2"]], "It swaps rows and columns.", "model-a"))

    def test_rate_limit(self):
        codes = [self.call("/api/explain", {"op": "T", "A": [[1]]})[0] for _ in range(4)]
        self.assertIn(429, codes)


class ExplainDown(Api):
    @staticmethod
    def explain(prompt):
        raise AllModelsFailed([("m", 503)])

    def test_result_still_returned_when_models_fail(self):
        s, b = self.call("/api/explain", {"op": "trace", "A": [[1, 2], [3, 4]]})
        self.assertEqual((s, b["value"], b["explanation"]), (200, "5", None))
        self.assertIn("explain_error", b)


if __name__ == "__main__":
    unittest.main()
