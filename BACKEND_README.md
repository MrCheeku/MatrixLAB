# MatrixLab backend

Exact-fraction matrix engine and HTTP API for the MatrixLab page. Standard library only, Python 3.11+.

| File | Purpose |
|---|---|
| `engine.py` | add, sub, mul, scale, transpose, det, inverse, plus rank, rref, trace, all exact |
| `server.py` | HTTP API and static page server |
| `resilient.py` | Retries, timeouts and ordered model fallback |
| `llm.py` | Anthropic transport and env configuration |
| `static/index.html` | The MatrixLab page (unchanged, still works on its own) |
| `test_*.py` | 27 tests, run with `python -m unittest discover -v` |

## Run
```
python server.py            # http://127.0.0.1:8000
```

## API
`POST /api/compute` with `{"op": "mul", "A": [["1","2"],["3","4"]], "B": [["0","1"],["1","0"]]}`.
Ops: add, sub, mul, scale (needs `k`), T, det, inv, rank, rref, trace. Cells may be numbers or strings like `"1/3"`.
Returns `{"ok": true, "kind": "matrix", "result": [...], "note": "..."}` or `{"kind": "scalar", "value": "18"}`.
Errors return 400 with `{"ok": false, "error": "..."}`.

`POST /api/explain` takes the same body, computes the exact answer in code, then asks an LLM to explain it. The model never produces the answer. If every model fails, you still get the exact result with `explanation: null`.

## Optional AI explanations
```
export ANTHROPIC_API_KEY=...
export MATRIXLAB_MODELS="first-model,second-model"   # fallback order, you choose
```
Each model gets 2 retries on 429/5xx/network errors (backoff, jitter, Retry-After), then the next model is tried. 401/403 stop immediately. Explain requests are limited to 10 per minute per client. Keys and prompts are never logged.

Other settings: `HOST`, `PORT`, `MATRIXLAB_CORS_ORIGIN` (off by default).
