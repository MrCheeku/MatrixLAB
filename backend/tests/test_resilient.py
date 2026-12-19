import unittest
from resilient import LLMError, AllModelsFailed, call_with_fallback
class FallbackTests(unittest.TestCase):
    def test_fallback_to_next_model(self):
        calls=[]
        def send(model,timeout):
            calls.append(model)
            if model=="first": raise LLMError(503)
            return "ready"
        model,text=call_with_fallback(["first","second"],send,max_retries=0)
        self.assertEqual((model,text),("second","ready"))
        self.assertEqual(calls,["first","second"])
    def test_auth_failure_stops(self):
        calls=[]
        def send(model,timeout): calls.append(model); raise LLMError(401)
        with self.assertRaises(AllModelsFailed): call_with_fallback(["a","b"],send)
        self.assertEqual(calls,["a"])
if __name__=="__main__": unittest.main()
