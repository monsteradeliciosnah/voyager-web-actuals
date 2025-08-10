Voyager Web (actuals): live search via duckduckgo_search, fetch with httpx, extract with trafilatura, summarize with OpenAI.

Quickstart: python3 -m venv .venv && source .venv/bin/activate && pip install -U pip && pip install -e .[all]
Run the API: uvicorn voyager_web.service:app --reload
Run CLI: voyagerweb run --help
Create a .env based on .env.example before first run.
