"""Anthropic Messages API transport and environment-based optional AI configuration."""
import json, os, socket, urllib.error, urllib.request
from resilient import LLMError, call_with_fallback
URL="https://api.anthropic.com/v1/messages"
def _retry_after(value):
    try: return float(value) if value is not None else None
    except ValueError: return None
def anthropic_sender(prompt,api_key,max_tokens=500):
    def send(model,timeout):
        payload={"model":model,"max_tokens":max_tokens,"messages":[{"role":"user","content":prompt}]}
        req=urllib.request.Request(URL,data=json.dumps(payload).encode(),method="POST",headers={"x-api-key":api_key,"anthropic-version":"2023-06-01","content-type":"application/json"})
        try:
            with urllib.request.urlopen(req,timeout=timeout) as response: data=json.load(response)
        except urllib.error.HTTPError as error:
            raise LLMError(error.code,_retry_after(error.headers.get("retry-after"))) from None
        except (urllib.error.URLError,socket.timeout,TimeoutError,ConnectionError,json.JSONDecodeError):
            raise LLMError(None,message="network error or timeout") from None
        return "".join(block.get("text","") for block in data.get("content",[]) if block.get("type")=="text")
    return send
def explainer_from_env():
    key=os.environ.get("ANTHROPIC_API_KEY")
    models=[m.strip() for m in os.environ.get("MATRIXLAB_MODELS","").split(",") if m.strip()]
    if not key or not models: return None
    return lambda prompt: call_with_fallback(models,anthropic_sender(prompt,key))
