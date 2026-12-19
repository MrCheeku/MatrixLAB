import unittest

from engine import MatrixError, compute


def r(op, A, B=None, k=None):
    return compute(op, A, B, k)


class Engine(unittest.TestCase):
    def test_add_sub(self):
        self.assertEqual(r("add", [["1", "2"]], [["3", "4"]])["result"], [["4", "6"]])
        self.assertEqual(r("sub", [[1, 2]], [[3, 4]])["result"], [["-2", "-2"]])

    def test_shape_mismatch(self):
        with self.assertRaisesRegex(MatrixError, "same size"):
            r("add", [[1, 2]], [[1], [2]])

    def test_mul(self):
        out = r("mul", [[1, 2], [3, 4]], [[0, 1], [1, 0]])
        self.assertEqual(out["result"], [["2", "1"], ["4", "3"]])
        with self.assertRaisesRegex(MatrixError, "columns"):
            r("mul", [[1, 2]], [[1, 2]])

    def test_scale_exact_fraction(self):
        self.assertEqual(r("scale", [["1/3", 1]], k="3")["result"], [["1", "3"]])
        self.assertEqual(r("scale", [["0.1"]], k="3")["result"], [["3/10"]])

    def test_transpose(self):
        self.assertEqual(r("T", [[1, 2, 3]])["result"], [["1"], ["2"], ["3"]])

    def test_det_matches_matrixlab_default(self):
        self.assertEqual(r("det", [[2, 1, 0], [1, 3, 1], [0, 1, 4]])["value"], "18")
        self.assertEqual(r("det", [[1, 2], [2, 4]])["value"], "0")

    def test_inverse_is_exact(self):
        out = r("inv", [[2, 1, 0], [1, 3, 1], [0, 1, 4]])
        self.assertEqual(out["result"][0], ["11/18", "-2/9", "1/18"])
        with self.assertRaisesRegex(MatrixError, "no inverse"):
            r("inv", [[1, 2], [2, 4]])

    def test_square_required(self):
        for op in ("det", "inv", "trace"):
            with self.assertRaisesRegex(MatrixError, "square"):
                r(op, [[1, 2, 3]])

    def test_rank_rref_trace(self):
        self.assertEqual(r("rank", [[1, 2], [2, 4]])["value"], "1")
        self.assertEqual(r("rref", [[1, 2], [3, 4]])["result"], [["1", "0"], ["0", "1"]])
        self.assertEqual(r("trace", [[1, 2], [3, 4]])["value"], "5")

    def test_bad_input(self):
        bad = [[["a"]], [["1/0"]], [[""]], [["1e999999"]], [[True]], [[1, 2], [3]], [], [[1] * 7], "x", [[None]]]
        for A in bad:
            with self.assertRaises(MatrixError):
                r("T", A)
        with self.assertRaises(MatrixError):
            r("nope", [[1]])
        with self.assertRaises(MatrixError):
            r("scale", [[1]], k="x")


if __name__ == "__main__":
    unittest.main()
