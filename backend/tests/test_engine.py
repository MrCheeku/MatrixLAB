import unittest
from engine import MatrixError, compute
class EngineTests(unittest.TestCase):
    def test_exact_fraction_add(self):
        self.assertEqual(compute("add",[["1/3"]],[["1/6"]])["result"],[["1/2"]])
    def test_multiply(self):
        self.assertEqual(compute("mul",[[1,2],[3,4]],[[0,1],[1,0]])["result"],[["2","1"],["4","3"]])
    def test_determinant_inverse(self):
        self.assertEqual(compute("det",[[2,1],[1,3]])["value"],"5")
        self.assertEqual(compute("inv",[[2,1],[1,3]])["result"],[["3/5","-1/5"],["-1/5","2/5"]])
    def test_rank_rref_trace_transpose(self):
        self.assertEqual(compute("rank",[[1,2],[2,4]])["value"],"1")
        self.assertEqual(compute("rref",[[1,2],[3,4]])["result"],[["1","0"],["0","1"]])
        self.assertEqual(compute("trace",[[1,2],[3,4]])["value"],"5")
        self.assertEqual(compute("T",[[1,2]])["result"],[["1"],["2"]])
    def test_invalid_shapes_and_inverse(self):
        for args in [("add",[[1,2]],[[1],[2]]),("inv",[[1,2],[2,4]])]:
            with self.assertRaises(MatrixError): compute(*args)
    def test_size_limit(self):
        with self.assertRaises(MatrixError): compute("T",[[0]*7])
if __name__=="__main__": unittest.main()
