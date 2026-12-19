"""Retries, timeouts and ordered model fallback for LLM calls.

Rules: retry only 429/500/502/503/504/529 and network errors, with exponential backoff, jitter and
Retry-After; after retries are used up, try the next model. 401/403 stop at once (another model
will not fix a bad key). 400/404 skip to the next model without retrying. Never logs keys or prompts.
"""
from __future__ import annotations

import logging
import random
import time

log = logging.getLogger("matrixlab.llm")
RETRYABLE = {429, 500, 502, 503, 504, 529}
FATAL = {401, 403}


class LLMError(Exception):
    def __init__(self, status=None, retry_after=None, message=""):
        super().__init__(message or f"LLM error {status}")
        self.status, self.retry_after = status, retry_after

    @property
    def retryable(self):
        return self.status is None or self.status in RETRYABLE  # None = network error or timeout


class AllModelsFailed(Exception):
    def __init__(self, attempts):
        super().__init__("All configured models failed.")
        self.attempts = attempts  # list of (model, status)


def call_with_fallback(models, send, *, max_retries=2, timeout=20.0, base_delay=0.5, max_delay=8.0,
                       max_retry_after=30.0, sleep=time.sleep, rand=random.random):
    """send(model, timeout) -> text. Returns (model_that_answered, text)."""
    attempts = []
    for model in models:
        for n in range(max_retries + 1):
            try:
                text = send(model, timeout)
                log.info("answered by %s on attempt %d", model, n + 1)
                return model, text
            except LLMError as e:
                attempts.append((model, e.status))
                log.warning("model %s failed (status %s) on attempt %d", model, e.status, n + 1)
                if e.status in FATAL:
                    raise AllModelsFailed(attempts) from e
                if not e.retryable:
                    break  # e.g. 400/404: try the next model
                if n < max_retries:
                    if e.retry_after is not None:
                        delay = min(float(e.retry_after), max_retry_after)
                    else:
                        delay = min(max_delay, base_delay * 2 ** n) * (0.5 + rand() / 2)
                    sleep(delay)
        log.warning("falling back from %s", model)
    raise AllModelsFailed(attempts)
