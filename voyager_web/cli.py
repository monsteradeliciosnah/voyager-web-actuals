import asyncio
import json

import typer

from .core import Agent
from .tools import TOOLS

app = typer.Typer(help="Voyager Web CLI")


@app.command()
def run(task: str = "search RAG best practices then summarize"):
    out = asyncio.get_event_loop().run_until_complete(Agent(TOOLS).run(task))
    typer.echo(json.dumps(out, indent=2))


if __name__ == "__main__":
    app()
