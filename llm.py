"""Anthropic Messages API transport (standard library only) and env-based configuration."""
import json
import os
import socket
import urllib.error
import urllib.request

from resilient import LLMError, call_with_fallback

URL = "https://api.anthropic.com/v1/messages"


def _retry_after(h):
    try:
        return float(h) if h is not None else None
    except ValueError:
        return None


def anthropic_sender(prompt: str, api_key: str, max_tokens: int = 500):
    body = json.dumps({"model": None, "max_tokens": max_tokens,
                       "messages": [{"role": "user", "content": prompt}]})

    def send(model, timeout):
        payload = json.loads(body)
        payload["model"] = model
        req = urllib.request.Request(URL, data=json.dumps(payload).encode(), method="POST", headers={
            "x-api-key": api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.load(r)
        except urllib.error.HTTPError as e:
            raise LLMError(e.code, _retry_after(e.headers.get("retry-after"))) from None
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, json.JSONDecodeError):
            raise LLMError(None, message="network error or timeout") from None
        return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")

    return send


def explainer_from_env():
    """Returns prompt -> (model, text), or None when AI explanations are not configured.

    ANTHROPIC_API_KEY: your key. MATRIXLAB_MODELS: comma-separated model names in fallback order.
    """
    key = os.environ.get("ANTHROPIC_API_KEY")
    models = [m.strip() for m in os.environ.get("MATRIXLAB_MODELS", "").split(",") if m.strip()]
    if not key or not models:
        return None
    return lambda prompt: call_with_fallback(models, anthropic_sender(prompt, key))
