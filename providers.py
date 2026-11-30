"""
backend/core/providers.py

The "ink" layer: one tiny interface, many models behind it.
Everything else in Curio (CurioCommunication, Reflector) only ever sees
`async generate(prompt) -> str`, so swapping models never touches them.

Keys come from environment variables. Never hardcode them: the repo is public.
"""

from __future__ import annotations

import os
from typing import AsyncIterator, Protocol


class Provider(Protocol):
    name: str

    async def generate(self, prompt: str) -> str: ...
    def stream(self, prompt: str) -> AsyncIterator[str]: ...


class ProviderError(Exception):
    pass


# ---------- local model via Ollama (the local-first default) ----------

class OllamaProvider:
    name = "ollama"

    def __init__(self, model: str, base_url: str = "http://localhost:11434", timeout: float = 120):
        self.model, self.base_url, self.timeout = model, base_url, timeout

    async def generate(self, prompt: str) -> str:
        import httpx  # pip install httpx

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                r = await client.post(f"{self.base_url}/api/generate",
                                      json={"model": self.model, "prompt": prompt, "stream": False})
                r.raise_for_status()
                return r.json()["response"]
        except Exception as e:
            raise ProviderError(f"ollama failed: {e}") from e

    async def stream(self, prompt: str) -> AsyncIterator[str]:
        import json
        import httpx

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                async with client.stream("POST", f"{self.base_url}/api/generate",
                                         json={"model": self.model, "prompt": prompt, "stream": True}) as r:
                    r.raise_for_status()
                    async for line in r.aiter_lines():
                        if line:
                            yield json.loads(line).get("response", "")
        except Exception as e:
            raise ProviderError(f"ollama stream failed: {e}") from e


# ---------- Google Gemini ----------

class GeminiProvider:
    name = "gemini"

    def __init__(self, model: str | None = None):
        # pip install google-genai ; the client reads GEMINI_API_KEY from the environment
        from google import genai

        if not os.environ.get("GEMINI_API_KEY"):
            raise ProviderError("GEMINI_API_KEY is not set")
        self.client = genai.Client()
        # model names change often, so keep it in config instead of code
        self.model = model or os.environ["CURIO_GEMINI_MODEL"]

    async def generate(self, prompt: str) -> str:
        try:
            resp = await self.client.aio.models.generate_content(model=self.model, contents=prompt)
            return resp.text or ""
        except Exception as e:
            raise ProviderError(f"gemini failed: {e}") from e

    async def stream(self, prompt: str) -> AsyncIterator[str]:
        try:
            async for chunk in await self.client.aio.models.generate_content_stream(
                    model=self.model, contents=prompt):
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            raise ProviderError(f"gemini stream failed: {e}") from e


# ---------- router: local first, cloud only if allowed ----------

class Router:
    """Tries providers in order. Cloud ones are skipped unless allow_cloud is True,
    so a user's files never leave the machine by accident."""

    def __init__(self, providers: list[Provider], cloud_names: set[str] | None = None,
                 allow_cloud: bool = False):
        self.providers = providers
        self.cloud_names = cloud_names or {"gemini"}
        self.allow_cloud = allow_cloud

    async def generate(self, prompt: str) -> str:
        errors = []
        for p in self.providers:
            if p.name in self.cloud_names and not self.allow_cloud:
                continue
            try:
                return await p.generate(prompt)
            except ProviderError as e:
                errors.append(str(e))
        raise ProviderError("all providers failed: " + "; ".join(errors) or "none allowed")
