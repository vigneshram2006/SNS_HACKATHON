from typing import TypedDict, Annotated, Sequence, Union
from langchain_core.messages import BaseMessage
from pydantic import BaseModel

class AgentState(TypedDict):
    """
    Represents the state of the agent workflow.
    """
    user_input: str
    plan: str
    data: str
    analysis: str
    final_response: str
    messages: Annotated[Sequence[BaseMessage], "messages"]
