from __future__ import annotations

import httpx
import trafilatura
from duckduckgo_search import DDGS
from pydantic_settings import BaseSettings

from .core import Tool


class Settings(BaseSettings):
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"


S = Settings(_env_file=".env", _env_file_encoding="utf-8")


def search(args):
    q = args.get("q", "")
    with DDGS() as ddgs:
        results = list(ddgs.text(q, max_results=5))
    return {"results": results}


def fetch(args):
    url = args.get("url")
    r = httpx.get(url, timeout=20)
    r.raise_for_status()
    text = trafilatura.extract(r.text) or ""
    return {"url": url, "text": text[:5000]}


def summarize(args):
    text = args.get("text", "")
    if S.openai_api_key:
        import httpx

        headers = {"Authorization": f"Bearer {S.openai_api_key}"}
        payload = {
            "model": S.openai_model,
            "messages": [
                {
                    "role": "user",
                    "content": f"Summarize this in 5 bullets:\n{text[:6000]}",
                }
            ],
        }
        r = httpx.post(
            "https://api.openai.com/v1/chat/completions",
            json=payload,
            headers=headers,
            timeout=30,
        )
        r.raise_for_status()
        return {"summary": r.json()["choices"][0]["message"]["content"]}
    return {"summary": text[:400]}


TOOLS = {
    "search": Tool("search", "DuckDuckGo search", search),
    "fetch": Tool("fetch", "HTTP fetch and text extraction", fetch),
    "summarize": Tool("summarize", "OpenAI summary", summarize),
}
