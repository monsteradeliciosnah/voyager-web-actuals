from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import Callable, Dict


@dataclass
class Tool:
    name: str
    desc: str
    fn: Callable[[dict], dict]


class Agent:
    def __init__(self, tools: Dict[str, Tool]):
        self.tools = tools
        self.session = str(uuid.uuid4())

    async def run(self, task: str) -> dict:
        steps = []
        if "search" in task.lower():
            steps.append({"search": self.tools["search"].fn({"q": task})})
        if "fetch" in task.lower() or "summarize" in task.lower():
            top = (
                steps[0]["search"]["results"][0]["href"]
                if steps and steps[0]["search"]["results"]
                else "https://example.com"
            )
            doc = self.tools["fetch"].fn({"url": top})
            steps.append({"fetch": doc})
            steps.append(
                {"summarize": self.tools["summarize"].fn({"text": doc.get("text", "")})}
            )
        return {"session": self.session, "task": task, "steps": steps}
