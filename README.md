<div align="center">

# MatrixLAB

### Think in matrices. Understand the math.

**An interactive, exact-arithmetic workspace for exploring linear algebra.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![No dependencies](https://img.shields.io/badge/Dependencies-None-16A34A?style=for-the-badge)](#)
[![Exact arithmetic](https://img.shields.io/badge/Arithmetic-Exact%20fractions-7C3AED?style=for-the-badge)](#)
[![Tests](https://img.shields.io/badge/Tests-Unittest-0EA5E9?style=for-the-badge)](#testing)

[Launch locally](#-quick-start) · [Features](#-what-you-can-do) · [API](#-http-api) · [Contributing](#-contributing)

</div>

---

## ✦ Overview

MatrixLAB is a focused linear algebra workspace built for students, learners, and anyone who wants to experiment with matrices. Enter values, choose an operation, and inspect the result in a responsive interface.

Its Python engine uses rational arithmetic, so values such as `1/3` remain exact instead of being silently rounded by floating-point calculations.

## ◈ What you can do

| Operation | What it does |
|---|---|
| Addition | Adds matrices of matching dimensions |
| Subtraction | Subtracts corresponding entries |
| Multiplication | Multiplies compatible matrices |
| Scalar multiplication | Multiplies every entry by a scalar |
| Transpose | Exchanges rows and columns |
| Determinant | Calculates the determinant of a square matrix |
| Inverse | Finds the inverse when it exists |
| Rank | Finds the number of pivot columns |
| RREF | Computes reduced row echelon form |
| Trace | Adds the main diagonal entries |

**Workspace features**
- Editable matrices with dimensions from 1×1 to 6×6.
- Identity, random and clear helpers.
- Swap matrices and reuse a computed result as a new input.
- Integer, decimal and fraction input.
- Responsive dark interface with keyboard-friendly controls.

## ✧ Why exact arithmetic?

Many basic calculators use floating-point arithmetic. MatrixLAB converts supported inputs into rational numbers and keeps calculations exact.

For example:

`1/3 + 1/6 = 1/2`

The engine returns the exact fraction rather than an approximation such as `0.5` produced through decimal formatting.

## 🚀 Quick start

### Requirements
- Python 3.11 or newer
- Git (optional)

### Run the application

```bash
git clone https://github.com/MrCheeku/MatrixLAB.git
cd MatrixLAB/backend
python server.py
```

Open **http://127.0.0.1:8000** in your browser.

No third-party Python packages are required. The calculation engine and HTTP server use the Python standard library.

### Run the tests

From the `backend` directory:

```bash
python -m unittest discover -s tests -v
```

## ☁️ Deploy to Render

A deployment blueprint is included in `render.yaml`.

1. Push this repository to GitHub.
2. In Render, choose **New → Blueprint** and connect this repository.
3. Render reads the blueprint, creates the web service, and provides a public URL.
4. Add `ANTHROPIC_API_KEY` and `MATRIXLAB_MODELS` as Render environment variables only if you want AI explanations.

The service binds to Render's assigned port and exposes `/api/health` as its health check. A public deployment is not created until you connect and deploy the repository in Render.

## 🧠 Optional AI explanations

MatrixLAB can optionally request a short, student-friendly explanation of a calculation through the Anthropic Messages API.

AI is **not** responsible for calculating the answer. The backend computes the exact result first, then supplies that result to the model with instructions to explain it without changing it.

Configure the environment before starting the server:

```bash
# macOS / Linux
export ANTHROPIC_API_KEY="your-key"
export MATRIXLAB_MODELS="your-model-id"
python server.py
```

PowerShell:

```powershell
$env:ANTHROPIC_API_KEY="your-key"
$env:MATRIXLAB_MODELS="your-model-id"
python server.py
```

AI explanations are disabled when these variables are absent. Never commit API keys to the repository.

## 🔌 HTTP API

The backend exposes a small JSON API.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Server and optional AI status |
| GET | `/api/ops` | Supported operations |
| POST | `/api/compute` | Exact matrix calculation |
| POST | `/api/explain` | Calculation plus optional AI explanation |

### Example request

```http
POST /api/compute
Content-Type: application/json
```

```json
{
  "op": "mul",
  "A": [["1", "2"], ["3", "4"]],
  "B": [["0", "1"], ["1", "0"]]
}
```

### Example response

```json
{
  "op": "mul",
  "kind": "matrix",
  "result": [["2", "1"], ["4", "3"]],
  "shape": [2, 2],
  "note": "Result is 2×2. Each cell is a row of A times a column of B.",
  "ok": true
}
```

Matrix cells may be integers, finite decimals, or fraction strings such as `"7/12"`. Invalid dimensions and unsupported operations return an HTTP 400 response with a readable error.

## 🛡️ Engineering notes

- Exact rational calculations use Python's `fractions.Fraction`.
- Matrix dimensions are capped at 6×6.
- Request bodies are size-limited.
- JSON responses use `Cache-Control: no-store`.
- AI explanation requests have a per-client rate limit.
- AI retries are bounded and use retry-after handling, backoff and model fallback.
- API keys and request bodies are not written to application logs.

## 📁 Project structure

```text
MatrixLAB/
├── .github/
│   └── workflows/
│       └── tests.yml
├── backend/
│   ├── engine.py
│   ├── llm.py
│   ├── resilient.py
│   ├── server.py
│   ├── requirements.txt
│   ├── static/
│   │   └── index.html
│   └── tests/
│       ├── test_engine.py
│       └── test_resilient.py
├── .gitignore
└── README.md
```

## 🧪 Testing

The test suite covers exact fractions, matrix multiplication, determinant, inverse, rank, RREF, trace, transpose, invalid dimensions, matrix-size limits, and AI fallback behavior.

Run all tests with:

```bash
python -m unittest discover -s tests -v
```

## 🤝 Contributing

Contributions, bug reports and thoughtful suggestions are welcome.

1. Fork the repository.
2. Create a focused branch.
3. Make and test your changes.
4. Open a pull request with a clear description.

Please include tests for changes to mathematical operations or API behavior.

## 📌 Project status

MatrixLAB is an actively evolving educational project. The local Python server is the supported way to run the complete application. AI explanations are optional and require your own API credentials.

---

<div align="center">

**Built with precision. Designed for understanding.**

[GitHub Repository](https://github.com/MrCheeku/MatrixLAB) · [Report an issue](https://github.com/MrCheeku/MatrixLAB/issues)

</div>
