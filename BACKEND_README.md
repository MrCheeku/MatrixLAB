# MatrixLAB Backend

The Python backend provides a standard-library HTTP API and an exact-rational matrix calculation engine. It can also serve the standalone browser calculator from `static/index.html`.

## Files

| Path | Purpose |
|---|---|
| `engine.py` | Matrix validation and exact operations using `fractions.Fraction`. |
| `server.py` | HTTP server, static page delivery, JSON API, request validation, and rate limiting. |
| `llm.py` | Optional Anthropic Messages API transport and environment configuration. |
| `resilient.py` | Bounded retries, backoff, Retry-After handling, and model fallback. |
| `static/index.html` | Standalone responsive matrix calculator page. |
| `tests/test_engine.py` | Matrix engine tests. |
| `tests/test_server.py` | HTTP API and static-page tests. |
| `tests/test_resilient.py` | Retry and fallback tests. |

## Run locally

From the repository root:

```bash
cd backend
python server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

The core backend uses only the Python standard library. No third-party installation is required.

## Matrix API

`POST /api/compute` accepts a JSON body. Example:

```json
{
  "op": "mul",
  "A": [["1", "2"], ["3", "4"]],
  "B": [["0", "1"], ["1", "0"]]
}
```

Supported operations: `add`, `sub`, `mul`, `scale` (requires `k`), `T`, `det`, `inv`, `rank`, `rref`, and `trace`.

Matrix entries may be integers, finite decimals, or fraction strings such as `"1/3"`. The Python engine uses exact rational arithmetic.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | Server and optional explanation availability. |
| `GET` | `/api/ops` | Lists backend operations. |
| `POST` | `/api/compute` | Computes an exact matrix result. |
| `POST` | `/api/explain` | Computes the exact result, then optionally requests an explanation. |

The static browser page is currently a standalone JavaScript calculator. It is served by this backend, but its visible calculations do not yet call the JSON API. The API can be used independently by other clients.

## Optional AI explanations

The `/api/explain` endpoint is disabled unless both environment variables are configured:

```bash
export ANTHROPIC_API_KEY="your-api-key"
export MATRIXLAB_MODELS="first-model,second-model"
python server.py
```

On Windows PowerShell:

```powershell
$env:ANTHROPIC_API_KEY="your-api-key"
$env:MATRIXLAB_MODELS="first-model,second-model"
python server.py
```

Models are attempted in the configured order. Retryable rate-limit, server, and network failures use bounded retries with backoff and Retry-After support. Authentication failures stop immediately. If every configured model fails, the endpoint still returns the exact matrix result and sets `explanation` to `null`.

Never commit API credentials. Configure them through environment variables or your hosting provider's secret settings.

Other server settings: `HOST`, `PORT`, and `MATRIXLAB_CORS_ORIGIN` (CORS is disabled by default).

## Tests

Run all backend tests from the `backend` directory:

```bash
python -m unittest discover -s tests -v
```
