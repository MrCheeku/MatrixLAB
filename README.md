<div align="center">

# MatrixLAB

### A precise workspace for matrix mathematics.

**Explore linear algebra through interactive calculations, exact rational arithmetic, and optional AI-powered explanations.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Backend-Standard%20Library-2F855A?style=flat-square)](#requirements)
[![Arithmetic](https://img.shields.io/badge/Arithmetic-Exact%20Rational-805AD5?style=flat-square)](#exact-arithmetic)
[![License](https://img.shields.io/badge/License-See%20Repository-64748B?style=flat-square)](LICENSE)

[Overview](#overview) · [Capabilities](#capabilities) · [Getting Started](#getting-started) · [API Reference](#http-api) · [Deployment](#deployment)

</div>

---

## Overview

MatrixLAB is an interactive linear algebra application for working with matrices in a clear, practical environment. It combines a lightweight browser interface with a Python calculation engine designed to preserve mathematical precision.

Create and edit matrices, select an operation, and inspect the result without installing a heavyweight numerical stack. For supported inputs, calculations use exact rational arithmetic rather than relying on binary floating-point approximations.

The application is intended for students, educators, and developers who want a straightforward way to explore core matrix operations.

## Capabilities

### Matrix operations

| Operation | API operation | Description |
|---|---|---|
| Addition | `add` | Adds matrices with matching dimensions. |
| Subtraction | `sub` | Subtracts corresponding matrix entries. |
| Multiplication | `mul` | Multiplies dimensionally compatible matrices. |
| Scalar multiplication | `scale` | Multiplies every entry by a scalar. |
| Transpose | `T` | Exchanges matrix rows and columns. |
| Determinant | `det` | Calculates the determinant of a square matrix. |
| Inverse | `inv` | Calculates the inverse when the matrix is invertible. |
| Rank | `rank` | Determines the number of pivot positions. |
| Reduced row echelon form | `rref` | Reduces a matrix to RREF. |
| Trace | `trace` | Calculates the sum of the main diagonal. |

### Interactive workspace

- Edit matrix entries directly in the browser.
- Work with matrix dimensions from 1×1 through 6×6.
- Initialize matrices with identity values or random values.
- Clear, swap, and reuse matrices and calculation results.
- Enter integers, finite decimals, and fraction values.
- Copy calculated results for use elsewhere.
- Use a responsive interface on desktop and mobile screens.

### Exact arithmetic

MatrixLAB uses Python's `fractions.Fraction` for its calculation engine. This keeps rational values exact throughout supported operations.

For example:

```text
1/3 + 1/6 = 1/2
```

The result is represented as the exact fraction `1/2`, rather than an approximate decimal value.

## Architecture

MatrixLAB keeps its responsibilities separated:

1. **Browser interface** — provides the matrix editor, operation controls, and result presentation.
2. **Calculation engine** — validates matrix inputs and performs exact mathematical operations.
3. **HTTP server** — serves the interface and exposes the JSON API.
4. **Optional explanation service** — sends completed calculations to an AI model for an educational explanation. It does not calculate or replace the mathematical result.

This separation keeps the core calculator usable without AI credentials or third-party backend packages.

## Getting started

### Requirements

- Python 3.11 or newer
- Git (optional, for cloning the repository)
- A modern web browser

### Run locally

Clone the repository and start the backend:

```bash
git clone https://github.com/MrCheeku/MatrixLAB.git
cd MatrixLAB/backend
python server.py
```

Then open:

```text
http://127.0.0.1:8000
```

The backend uses the Python standard library; no third-party Python packages are required for the core application.

### Run the test suite

From the `backend` directory:

```bash
python -m unittest discover -s tests -v
```

## Optional AI explanations

MatrixLAB can provide student-friendly explanations through the Anthropic Messages API. The exact calculation is performed by the local Python engine first; the AI service is used only to explain the completed result.

AI explanations are optional and remain disabled unless the required environment variables are configured.

Set the variables before starting the server:

**macOS / Linux**

```bash
export ANTHROPIC_API_KEY="your-api-key"
export MATRIXLAB_MODELS="your-model-id"
python server.py
```

**Windows PowerShell**

```powershell
$env:ANTHROPIC_API_KEY="your-api-key"
$env:MATRIXLAB_MODELS="your-model-id"
python server.py
```

Use a valid model identifier supported by your Anthropic account. Keep credentials in environment variables or a secure deployment secret store. Do not commit API keys to source control.

## HTTP API

The backend exposes a JSON API for calculations and optional explanations.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Returns server health and optional AI availability. |
| `GET` | `/api/ops` | Lists supported matrix operations. |
| `POST` | `/api/compute` | Performs a matrix calculation. |
| `POST` | `/api/explain` | Returns a calculation with an optional AI explanation. |

### Calculation request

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

Matrix entries can be supplied as integers, finite decimals, or fraction strings such as `"7/12"`. Invalid operations and incompatible dimensions return an HTTP 400 response with an error message.

## Deployment

A Render Blueprint is provided in the repository as `render.yaml`.

1. Sign in to [Render](https://render.com/).
2. Select **New → Blueprint**.
3. Connect the `MrCheeku/MatrixLAB` GitHub repository.
4. Review the service configuration and deploy the Blueprint.
5. If AI explanations are required, add `ANTHROPIC_API_KEY` and `MATRIXLAB_MODELS` in the service's environment settings.

The service is configured to bind to the platform-provided port and use `/api/health` for its health check.

**Deployment note:** the presence of `render.yaml` does not itself publish the application. A public instance becomes available after the repository is connected and deployed through Render.

## Reliability and implementation notes

- Rational calculations are implemented with Python's `fractions.Fraction`.
- Matrix dimensions are limited to 6×6.
- Request bodies are size-limited.
- API responses include `Cache-Control: no-store`.
- AI explanation requests are rate-limited per client.
- AI requests use bounded retries, retry-after handling, backoff, and model fallback.
- API credentials and request bodies are not written to application logs.
- Automated tests run through the repository's GitHub Actions workflow.

## Repository structure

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
│       ├── test_resilient.py
│       └── test_server.py
├── .gitignore
├── README.md
└── render.yaml
```

## Testing

The automated test suite covers the calculation engine, server endpoints, validation behavior, and resilient AI request handling.

Run the tests locally from the `backend` directory:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs the test suite on pushes and pull requests targeting the main branch.

## Contributing

Contributions that improve correctness, usability, documentation, or test coverage are welcome.

1. Fork the repository.
2. Create a branch for your change.
3. Implement the change and add or update relevant tests.
4. Run the test suite locally.
5. Open a pull request with a concise description of the change.

For mathematical changes, include test cases that demonstrate the expected behavior, including edge cases where appropriate.

## Project status

MatrixLAB is an evolving educational software project. The core matrix calculator runs locally without third-party backend dependencies. AI explanations are an optional integration and require user-provided Anthropic credentials.

For bug reports or feature requests, use the [GitHub Issues](https://github.com/MrCheeku/MatrixLAB/issues) page.

---

<div align="center">

**MatrixLAB**  
*Precision in computation. Clarity in learning.*

Maintained by **[MrCheeku](https://github.com/MrCheeku)**

[Repository](https://github.com/MrCheeku/MatrixLAB) · [Issues](https://github.com/MrCheeku/MatrixLAB/issues)

</div>
