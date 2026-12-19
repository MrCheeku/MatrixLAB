"""Exact-rational matrix engine behind MatrixLab. No floating-point rounding."""
from __future__ import annotations

import math
import re
from fractions import Fraction

MAX_DIM = 6
OPS = ("add", "sub", "mul", "scale", "T", "det", "inv", "rank", "rref", "trace")
TWO_MATRIX_OPS = ("add", "sub", "mul")


class MatrixError(ValueError):
    """A problem with the user's input that they can fix."""


def cell(v, name="A", i=0, j=0) -> Fraction:
    where = f"Matrix {name}, row {i + 1}, column {j + 1}"
    if isinstance(v, bool):
        raise MatrixError(f"{where}: enter a number or a fraction.")
    if isinstance(v, int):
        return Fraction(v)
    if isinstance(v, float) and math.isfinite(v):
        return Fraction(str(v))
    if isinstance(v, str):
        t = v.strip().replace("−", "-")
        if t and len(t) <= 40 and not re.search("[eE]", t):
            try:
                return Fraction(t)
            except (ValueError, ZeroDivisionError):
                pass
    raise MatrixError(f"{where}: enter a number or a fraction.")


def matrix(M, name="A"):
    if not isinstance(M, list) or not M or not all(isinstance(r, list) and r for r in M):
        raise MatrixError(f"Matrix {name} must be a non-empty list of rows.")
    if len(M) > MAX_DIM or len(M[0]) > MAX_DIM:
        raise MatrixError(f"Matrix {name} can be at most {MAX_DIM}×{MAX_DIM}.")
    if any(len(r) != len(M[0]) for r in M):
        raise MatrixError(f"Matrix {name}: every row needs the same number of entries.")
    return [[cell(v, name, i, j) for j, v in enumerate(r)] for i, r in enumerate(M)]


def fmt(x) -> str:
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def out(M):
    return [[fmt(x) for x in r] for r in M]


def rref(M):
    m = [r[:] for r in M]
    rows, cols, piv, r = len(m), len(m[0]), [], 0
    for c in range(cols):
        if r >= rows:
            break
        p = next((i for i in range(r, rows) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        d = m[r][c]
        m[r] = [v / d for v in m[r]]
        for i in range(rows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    return m, piv


def det(M) -> Fraction:
    m, n, d = [r[:] for r in M], len(M), Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            if f:
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d


def compute(op, A, B=None, k=None) -> dict:
    """Run one operation. Returns a JSON-ready dict or raises MatrixError."""
    if op not in OPS:
        raise MatrixError(f"Unknown operation. Choose one of: {', '.join(OPS)}.")
    A = matrix(A, "A")
    ra, ca = len(A), len(A[0])
    B = matrix(B, "B") if op in TWO_MATRIX_OPS else None

    def mat(M, note):
        return {"op": op, "kind": "matrix", "result": out(M), "shape": [len(M), len(M[0])], "note": note}

    def scalar(label, v):
        return {"op": op, "kind": "scalar", "label": label, "value": fmt(v)}

    if op in ("add", "sub"):
        rb, cb = len(B), len(B[0])
        if (ra, ca) != (rb, cb):
            raise MatrixError(f"A is {ra}×{ca} and B is {rb}×{cb}. Both matrices need the same size to "
                              f"{'add' if op == 'add' else 'subtract'}.")
        s = 1 if op == "add" else -1
        return mat([[a + s * b for a, b in zip(x, y)] for x, y in zip(A, B)], "Entry by entry.")
    if op == "mul":
        rb, cb = len(B), len(B[0])
        if ca != rb:
            raise MatrixError(f"A has {ca} columns but B has {rb} rows. Make A’s columns equal B’s rows to multiply.")
        P = [[sum((r[t] * B[t][j] for t in range(ca)), Fraction(0)) for j in range(cb)] for r in A]
        return mat(P, f"Result is {ra}×{cb}. Each cell is a row of A times a column of B.")
    if op == "scale":
        kk = cell(k, "k")
        return mat([[v * kk for v in r] for r in A], "Every entry of A multiplied by k.")
    if op == "T":
        return mat([list(c) for c in zip(*A)], "Rows become columns.")
    if op == "rank":
        return scalar("rank(A)", len(rref(A)[1]))
    if op == "rref":
        return mat(rref(A)[0], "Reduced row echelon form.")
    if ra != ca:
        raise MatrixError(f"This operation needs a square matrix. A has {ra} rows and {ca} columns.")
    if op == "det":
        return scalar("det(A)", det(A))
    if op == "trace":
        return scalar("trace(A)", sum((A[i][i] for i in range(ra)), Fraction(0)))
    if det(A) == 0:  # inv
        raise MatrixError("det(A) is 0, so A has no inverse. Change a value to make the rows independent.")
    R, _ = rref([r + [Fraction(int(i == j)) for j in range(ca)] for i, r in enumerate(A)])
    return mat([r[ca:] for r in R], "Found by row reducing [A | I].")
