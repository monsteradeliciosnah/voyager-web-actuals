from fastapi import FastAPI
from pydantic import BaseModel

from .core import Agent
from .tools import TOOLS

app = FastAPI(title="Voyager Web (actuals)")


class RunRequest(BaseModel):
    task: str


@app.post("/run")
async def run(req: RunRequest):
    return await Agent(TOOLS).run(req.task)


@app.get("/health")
async def health():
    return {"status": "ok"}
