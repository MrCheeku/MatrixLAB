<div align="center">

<img src="assets/header.svg" alt="MatrixLAB — a precise workspace for matrix mathematics" width="100%" />

<p>
  <a href="https://github.com/MrCheeku/MatrixLAB"><img src="https://img.shields.io/github/stars/MrCheeku/MatrixLAB?style=for-the-badge&label=STARS" alt="GitHub stars" /></a>
  <a href="https://github.com/MrCheeku/MatrixLAB"><img src="https://img.shields.io/github/last-commit/MrCheeku/MatrixLAB?style=for-the-badge&label=UPDATED" alt="Last commit" /></a>
  <a href="https://github.com/MrCheeku/MatrixLAB"><img src="https://img.shields.io/github/repo-size/MrCheeku/MatrixLAB?style=for-the-badge&label=SIZE" alt="Repository size" /></a>
  <a href="https://github.com/MrCheeku/MatrixLAB/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/MrCheeku/MatrixLAB/tests.yml?branch=main&style=for-the-badge&label=TESTS" alt="GitHub Actions test status" /></a>
</p>

<p><strong>Enter matrices • Compute exactly • Understand the result</strong></p>

<a href="https://github.com/MrCheeku"><img src="https://img.shields.io/badge/ENGINEERED%20BY-Mr.Cheeku-111827?style=for-the-badge&logo=github&logoColor=white" alt="Engineered by Mr.Cheeku — open GitHub profile" /></a>

</div>

---

## 🧮 What is MatrixLAB?

**MatrixLAB** is an interactive linear algebra workspace designed to make matrix calculations clear, accessible, and precise. It combines a responsive browser interface with a lightweight Python engine that performs calculations using exact rational arithmetic.

Create matrices, choose an operation, and inspect the result in one focused workspace. Instead of relying on approximate floating-point calculations, MatrixLAB preserves rational values such as `1/3` throughout supported operations.

> **Core principle:** mathematical calculations are performed by the Python engine. Optional AI explanations help interpret completed results; they do not replace or determine the answer.

### ✨ Highlights

| Capability | What it does |
|---|---|
| **Matrix Calculator** | Performs 10 core operations, including arithmetic, determinant, inverse, rank, RREF, and trace. |
| **Exact Arithmetic** | Uses Python's `fractions.Fraction` to preserve rational results without floating-point rounding. |
| **Interactive Workspace** | Provides editable matrices, dimension controls, and quick-fill helpers. |
| **Result Reuse** | Copies results and reuses them as a new matrix input. |
| **Optional AI Explanations** | Uses the Anthropic Messages API to explain a calculation after the exact result has been computed. |
| **Lightweight Backend** | Runs the core application using the Python standard library, without third-party backend packages. |
| **Automated Tests** | Checks the calculation engine, HTTP endpoints, validation, and resilient AI request handling. |

---

## ✨ Core Experience

```text
Create Matrix → Choose Operation → Calculate → Inspect Result → Understand
```

MatrixLAB supports matrix dimensions from **1×1 to 6×6** and accepts integer, finite decimal, and fraction inputs.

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
| Rank | `rank` | Determines the number of pivot positions. |
| Reduced row echelon form | `rref` | Computes the reduced row echelon form. |
| Trace | `trace` | Adds the entries on the main diagonal. |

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

The application is intentionally divided into a browser interface, calculation engine, HTTP layer, and optional explanation service.

```mermaid
flowchart TB
    A["🧮 MatrixLAB"] --> B["🖥️ Browser Workspace"]
    B --> C["🔌 Python HTTP Server"]
    C --> D["🧠 Matrix Calculation Engine"]
    D --> E["📐 Exact Rational Result"]
    E --> F["📊 Result Display"]
    E --> G["💬 Optional AI Explanation"]
    G --> H["☁️ Anthropic Messages API"]

    classDef root fill:#7c3aed,stroke:#c4b5fd,color:#fff,stroke-width:3px;
    classDef ui fill:#2563eb,stroke:#93c5fd,color:#fff,stroke-width:2px;
    classDef backend fill:#475569,stroke:#cbd5e1,color:#fff,stroke-width:2px;
    classDef math fill:#0891b2,stroke:#67e8f9,color:#fff,stroke-width:2px;
    classDef result fill:#059669,stroke:#6ee7b7,color:#fff,stroke-width:2px;
    classDef ai fill:#d97706,stroke:#fcd34d,color:#fff,stroke-width:2px;

    class A root;
    class B ui;
    class C backend;
    class D math;
    class E,F result;
    class G,H ai;

    linkStyle default stroke:#94a3b8,stroke-width:2px;
```

### 🔄 How the pieces connect

```text
🖥️ Browser Interface
        │
        ▼
🔌 Python HTTP Server
        │
        ▼
🧠 Matrix Engine ─────────────► 📐 Exact Result
                                      │
                         ┌────────────┴────────────┐
                         ▼                         ▼
                  📊 Result UI             💬 Optional AI
                                                   │
                                                   ▼
                                         ☁️ Anthropic API
```

The AI integration is optional. Matrix calculations remain available without an Anthropic API key.

<details>
<summary>📂 View Project Structure</summary>

```text
MatrixLAB/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── assets/
│   ├── header.svg
│   └── footer.svg
│
├── backend/
│   ├── engine.py
│   ├── llm.py
│   ├── resilient.py
│   ├── server.py
│   ├── requirements.txt
│   │
│   ├── static/
│   │   └── index.html
│   │
│   └── tests/
│       ├── test_engine.py
│       ├── test_resilient.py
│       └── test_server.py
│
├── .gitignore
├── README.md
└── render.yaml
```

</details>

---

## 🎯 Exact Arithmetic

Many calculators use floating-point values, which can introduce tiny representation errors into some calculations. MatrixLAB uses Python's `fractions.Fraction` to represent rational values exactly.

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
cd backend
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

The calculation engine computes the exact answer first. The AI service receives the calculation context to explain the result; it is not used as the mathematical source of truth.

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

Run the tests from the `backend` directory:

```bash
python -m unittest discover -s tests -v
```

---

## ☁️ Deployment

A [Render Blueprint](render.yaml) is included for deployment.

1. Open [Render](https://render.com/).
2. Select **New → Blueprint**.
3. Connect the `MrCheeku/MatrixLAB` repository.
4. Review the service configuration and deploy.
5. Add `ANTHROPIC_API_KEY` and `MATRIXLAB_MODELS` as environment variables only if AI explanations are required.

The service is configured to bind to the platform-provided port and use `/api/health` as its health check.

> **Deployment status:** the Blueprint configuration is in the repository. A public hosted instance is not available until the repository is connected and deployed through Render.

---

## 📌 Project Status

MatrixLAB is an evolving educational project. The local matrix calculator and its exact-arithmetic engine are the core experience; AI explanations are an optional integration that requires user-provided Anthropic credentials.

For questions, bugs, or feature requests, open an issue in the [MatrixLAB repository](https://github.com/MrCheeku/MatrixLAB/issues).

---

## 🌐 Official Links

<div align="center">

<a href="https://techwithcheeku.lovable.app/"><img src="https://img.shields.io/badge/Visit%20Tech%20with%20Cheeku-Website-7c3aed?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Visit Tech with Cheeku website" /></a>

<a href="https://whatsapp.com/channel/0029Vb9OpwgD8SDvISwrn73Y"><img src="https://img.shields.io/badge/Join%20WhatsApp%20Channel-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="Join Tech with Cheeku WhatsApp channel" /></a>

<a href="https://discord.gg/c9Ce54dw96"><img src="https://img.shields.io/badge/Join%20My%20Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Join My Discord" /></a>

</div>

---

## 👨‍💻 Engineered By

<div align="center">

<a href="https://github.com/MrCheeku"><img src="https://avatars.githubusercontent.com/u/235286067?v=4" width="88" height="88" alt="Mr.Cheeku GitHub avatar" /></a>

### **Mr.Cheeku**

<a href="https://github.com/MrCheeku"><img src="https://img.shields.io/badge/Visit%20Developer%20Profile-↗-111827?style=for-the-badge&logo=github&logoColor=white" alt="Visit Mr.Cheeku's GitHub profile" /></a>

</div>

---

<div align="center">

<a href="https://github.com/MrCheeku/MatrixLAB/issues">Report an issue</a>
&nbsp;•&nbsp;
<a href="https://github.com/MrCheeku/MatrixLAB">View source</a>
&nbsp;•&nbsp;
<a href="https://github.com/MrCheeku">Developer profile</a>

<br /><br />

<img src="assets/footer.svg" alt="MatrixLAB footer — precision in computation, clarity in learning" width="100%" />

</div>
