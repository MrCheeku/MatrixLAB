import unittest

from resilient import AllModelsFailed, LLMError, call_with_fallback


def scripted(events):
    calls = []

    def send(model, timeout):
        calls.append((model, timeout))
        e = events[len(calls) - 1]
        if isinstance(e, Exception):
            raise e
        return e

    return send, calls


class Fallback(unittest.TestCase):
    def run_it(self, events, models=("m1", "m2"), **kw):
        send, calls = scripted(events)
        sleeps = []
        kw.setdefault("rand", lambda: 0)
        try:
            res = call_with_fallback(list(models), send, sleep=sleeps.append, **kw)
        except AllModelsFailed as e:
            res = e
        return res, calls, sleeps

    def test_success_first_try(self):
        res, calls, sleeps = self.run_it(["ok"])
        self.assertEqual((res, len(calls), sleeps), (("m1", "ok"), 1, []))

    def test_429_honours_retry_after_then_succeeds(self):
        res, calls, sleeps = self.run_it([LLMError(429, retry_after=3), "ok"])
        self.assertEqual((res, sleeps), (("m1", "ok"), [3.0]))

    def test_5xx_backs_off_exponentially_with_jitter(self):
        res, calls, sleeps = self.run_it([LLMError(503), LLMError(503), "ok"])
        self.assertEqual(sleeps, [0.25, 0.5])  # base*2**n * (0.5 + 0)
        self.assertEqual(res[0], "m1")

    def test_exhausted_retries_fall_back_in_order(self):
        res, calls, _ = self.run_it([LLMError(500)] * 3 + ["from m2"])
        self.assertEqual(res, ("m2", "from m2"))
        self.assertEqual([m for m, _ in calls], ["m1", "m1", "m1", "m2"])

    def test_timeout_is_retryable_and_passed_through(self):
        res, calls, _ = self.run_it([LLMError(None), "ok"], timeout=5)
        self.assertEqual((res[1], calls[0][1]), ("ok", 5))

    def test_auth_error_stops_everything(self):
        res, calls, _ = self.run_it([LLMError(401), "never"])
        self.assertIsInstance(res, AllModelsFailed)
        self.assertEqual(len(calls), 1)

    def test_400_skips_to_next_model_without_retry(self):
        res, calls, sleeps = self.run_it([LLMError(400), "ok"])
        self.assertEqual((res, [m for m, _ in calls], sleeps), (("m2", "ok"), ["m1", "m2"], []))

    def test_all_fail(self):
        res, calls, _ = self.run_it([LLMError(529)] * 6)
        self.assertIsInstance(res, AllModelsFailed)
        self.assertEqual(len(calls), 6)

    def test_retry_after_is_capped_and_no_sleep_before_fallback(self):
        _, _, sleeps = self.run_it([LLMError(429, retry_after=999)] * 3 + ["ok"], max_retries=2)
        self.assertEqual(sleeps, [30.0, 30.0])  # none after the last attempt on m1


if __name__ == "__main__":
    unittest.main()
