<div align="center">

<img src="assets/header.svg" alt="MatrixLAB — a precise workspace for matrix mathematics" width="100%" />

<p><strong>Enter matrices • Compute exactly • Understand the result</strong></p>

</div>

<p align="center">
  <a href="https://mrcheeku.github.io/MatrixLAB/">
    <img src="https://img.shields.io/badge/LIVE%20PREVIEW-OPEN%20WEBSITE-2563EB?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Open MatrixLAB Live Preview">
  </a>
</p>

---

## 🧮 What is MatrixLAB?

**MatrixLAB** is an interactive linear algebra workspace that combines a standalone browser calculator with a lightweight Python API.

The supplied browser page lets you edit matrices and calculate common operations directly in JavaScript. Separately, the Python API provides exact rational calculations using `fractions.Fraction`, plus optional AI explanations through a dedicated endpoint.

> **Implementation note:** the current browser page does not call the Python API. Its visible calculations run locally in JavaScript; exact rational arithmetic and AI explanations are available through the Python API endpoints.

### ✨ Highlights

| Capability | What it does |
|---|---|
| **Browser Calculator** | Provides seven interactive operations: add, subtract, multiply, scalar multiplication, transpose, determinant, and inverse. |
| **Exact Python API** | Supports 10 operations and preserves rational values with `fractions.Fraction`. |
| **Interactive Workspace** | Includes editable matrices, dimension controls, identity/random/clear helpers, and result reuse. |
| **Optional AI Endpoint** | The `/api/explain` endpoint can explain an exact API result using the Anthropic Messages API. It is not currently connected to the browser page. |
| **Lightweight Backend** | Uses the Python standard library; no third-party backend packages are required. |
| **Automated Tests** | Covers matrix operations, HTTP endpoints, input validation, retries, and AI model fallback. |

---

## ✨ Core Experience

```text
Create Matrix → Choose Operation → Calculate → Inspect Result → Understand
```

The browser calculator supports matrix dimensions from **1×1 to 6×6** and accepts integer, decimal, and fraction-style inputs. Browser calculations use JavaScript numbers, so fractional results are approximate. The Python API also enforces a 6×6 maximum and computes exact rational results.

### Supported operations

| Operation | API code | Description |
|---|---|---|
| Addition | `add` | Adds matrices with matching dimensions. |
| Subtraction | `sub` | Subtracts corresponding entries. |
| Multiplication | `mul` | Multiplies compatible matrices. |
| Scalar multiplication | `scale` | Multiplies every entry by a scalar. |
| Transpose | `T` | Exchanges rows and columns. |
| Determinant | `det` | Calculates the determinant of a square matrix. |
| Inverse | `inv` | Finds the inverse when it exists. |
| Rank | `rank` | Determines the number of pivot positions (**API only**). |
| Reduced row echelon form | `rref` | Computes the reduced row echelon form (**API only**). |
| Trace | `trace` | Adds the entries on the main diagonal (**API only**). |

---

## 🧰 Tech Stack

<div align="center">

### Backend & Runtime
<img src="https://skillicons.dev/icons?i=python" alt="Python" />

<img src="https://img.shields.io/badge/HTTP-Standard%20Library-2563eb?style=flat-square" alt="Python standard library HTTP server" />
<img src="https://img.shields.io/badge/Fractions-Exact%20Rational%20Arithmetic-7c3aed?style=flat-square" alt="Exact rational arithmetic" />

### Frontend
<img src="https://img.shields.io/badge/HTML5-Interface-E34F26?style=flat-square&logo=html5&logoColor=white" alt="HTML5" />
<img src="https://img.shields.io/badge/CSS3-Responsive%20UI-1572B6?style=flat-square&logo=css3&logoColor=white" alt="CSS3" />
<img src="https://img.shields.io/badge/JavaScript-Interactive%20Workspace-F7DF1E?style=flat-square&logo=javascript&logoColor=111827" alt="JavaScript" />

### Optional AI Integration
<img src="https://img.shields.io/badge/Anthropic-Messages%20API-191919?style=flat-square" alt="Anthropic Messages API" />

### Quality & Deployment
<img src="https://img.shields.io/badge/Tests-Python%20unittest-0EA5E9?style=flat-square" alt="Python unittest" />
<img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
<img src="https://img.shields.io/badge/Deployment-Render-46E3B7?style=flat-square&logo=render&logoColor=111827" alt="Render" />

</div>

---

## 🧭 Project Architecture

The browser page and Python API are currently separate calculation paths. The Python server delivers the page and also exposes an independent JSON API.

```mermaid
flowchart TB
    A["🧮 MatrixLAB"] --> B["🖥️ Browser Workspace"]
    B --> C["⚡ JavaScript Calculator"]
    C --> D["📊 Browser Result"]
    A --> E["🔌 Python HTTP Server"]
    E --> F["🧠 Exact Matrix Engine"]
    F --> G["📐 Rational API Result"]
    E --> H["💬 Optional Explain Endpoint"]
    H --> I["☁️ Anthropic Messages API"]

    classDef root fill:#7c3aed,stroke:#c4b5fd,color:#fff,stroke-width:3px;
    classDef ui fill:#2563eb,stroke:#93c5fd,color:#fff,stroke-width:2px;
    classDef backend fill:#475569,stroke:#cbd5e1,color:#fff,stroke-width:2px;
    classDef math fill:#0891b2,stroke:#67e8f9,color:#fff,stroke-width:2px;
    classDef result fill:#059669,stroke:#6ee7b7,color:#fff,stroke-width:2px;
    classDef ai fill:#d97706,stroke:#fcd34d,color:#fff,stroke-width:2px;

    class A root;
    class B,C ui;
    class E backend;
    class F math;
    class D,G result;
    class H,I ai;
    linkStyle default stroke:#94a3b8,stroke-width:2px;
```

### 🔄 How the pieces connect

```text
Browser page:
Browser → JavaScript calculator → displayed result

Python API:
HTTP request → Python server → exact matrix engine → JSON result
                                           │
                              Optional /api/explain request
                                           │
                                           ▼
                                  Anthropic Messages API
```

The static page is served at `/`. It currently performs its visible calculations in the browser and does not send them to `/api/compute`. The Python API can be used independently by another client. AI explanations are optional and remain unavailable unless the required environment variables are configured.
<details>
<summary>📂 View Project Structure</summary>

```text
MatrixLAB/
│
├── .github/
│   └── workflows/
│       ├── static.yml
│       └── tests.yml
│
├── assets/
│   ├── header.svg
│   └── footer.svg
│
├── static/
│   └── index.html
│
├── index.html
├── engine.py
├── llm.py
├── resilient.py
├── server.py
│
├── test_engine.py
├── test_resilient.py
├── test_server.py
│
├── BACKEND_README.md
├── requirements.txt
├── .gitignore
├── README.md
└── render.yaml
```

</details>

---

## 🎯 Exact Arithmetic (Python API)

The Python calculation engine uses `fractions.Fraction` to represent rational values exactly. This avoids floating-point rounding in API results. The standalone browser page uses JavaScript numbers and is therefore approximate for some fractional calculations.

**Example**

```text
Input:   1/3 + 1/6
Output:  1/2
```

This approach is especially useful when learning fraction-based matrix operations and checking hand-worked solutions.

---

## 🚀 Getting Started

### Requirements

- Python **3.11 or newer**
- Git (optional)
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/MrCheeku/MatrixLAB.git
cd MatrixLAB
```

### 2. Start the application

```bash
python server.py
```

### 3. Open MatrixLAB

Visit the local address in your browser:

```text
http://127.0.0.1:8000
```

**No third-party Python packages are required** for the core backend. The included `requirements.txt` documents that dependency-free setup.

---

## 🧠 Optional AI Explanations

MatrixLAB can request a student-friendly explanation of a completed calculation through the **Anthropic Messages API**.

The `/api/explain` endpoint computes the exact answer with the Python engine first. The AI service receives that result and its calculation context to explain it; it is not used as the mathematical source of truth. The current static browser page does not yet expose or call this endpoint.

### Configure environment variables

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

AI explanations remain unavailable when these variables are not configured. Use a model identifier supported by your Anthropic account.

> 🔐 **Credential safety:** never commit API keys to Git, README files, screenshots, or public issue reports. Configure secrets through environment variables or your hosting provider's secret settings.

---

## 🔌 HTTP API

MatrixLAB exposes a small JSON API for calculations and optional explanations.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Reports server health and optional AI availability. |
| `GET` | `/api/ops` | Lists supported matrix operations. |
| `POST` | `/api/compute` | Executes a matrix calculation. |
| `POST` | `/api/explain` | Calculates and optionally explains a result. |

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

Matrix entries can be integers, finite decimals, or fraction strings such as `"7/12"`. Invalid operations and incompatible dimensions return an HTTP 400 response with an error message.

---

## 🛡️ Reliability & Implementation

MatrixLAB includes several safeguards and engineering choices:

- **Exact calculations:** rational arithmetic through Python's `fractions.Fraction`.
- **Input limits:** matrix dimensions are capped at 6×6 and request bodies are size-limited.
- **HTTP response handling:** API responses include `Cache-Control: no-store`.
- **AI rate limiting:** explanation requests are rate-limited per client.
- **Resilient AI requests:** bounded retries, retry-after handling, backoff, and model fallback.
- **Privacy-conscious logging:** API credentials and request bodies are not written to application logs.
- **Automated verification:** GitHub Actions runs the Python test suite on pushes and pull requests to `main`.

---

## 🧪 Testing

The test suite covers:

- Exact fraction arithmetic and matrix operations.
- Determinants, inverses, rank, RREF, transpose, and trace.
- Invalid inputs, incompatible dimensions, and matrix-size limits.
- HTTP server endpoints and error handling.
- Resilient AI request behavior and fallback handling.

Run the tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

---

## ☁️ Deployment

### GitHub Pages

The standalone browser calculator is published with GitHub Pages:

**[Open MatrixLAB Live](https://mrcheeku.github.io/MatrixLAB/)**

The repository includes a root-level `index.html` for the Pages entry point. The `static/index.html` copy remains available for the Python HTTP server.

The Pages workflow at `.github/workflows/static.yml` publishes the repository root whenever changes are pushed to `main`.

### Render (Python API)

A [Render Blueprint](render.yaml) is also included for running the Python HTTP API.

1. Open [Render](https://render.com/).
2. Select **New → Blueprint**.
3. Connect the `MrCheeku/MatrixLAB` repository.
4. Review the service configuration and deploy.
5. Add `ANTHROPIC_API_KEY` and `MATRIXLAB_MODELS` as environment variables only if AI explanations are required.

The service binds to the platform-provided port and uses `/api/health` as its health check.

---

## 📌 Project Status

MatrixLAB is an evolving educational project. The local matrix calculator and its exact-arithmetic engine are the core experience; AI explanations are an optional integration that requires user-provided Anthropic credentials.

For questions, bugs, or feature requests, open an issue in the [MatrixLAB repository](https://github.com/MrCheeku/MatrixLAB/issues).

<br /><br />

<img src="assets/footer.svg" alt="MatrixLAB footer — precision in computation, clarity in learning" width="100%" />

</div>
