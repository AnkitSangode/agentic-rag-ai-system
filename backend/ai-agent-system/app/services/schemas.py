from pydantic import BaseModel
from typing import Literal


class ToolInput(BaseModel):
    query: str


class AgentAction(BaseModel):
    tool: Literal["rag", "search", "generate"]
    input: ToolInput