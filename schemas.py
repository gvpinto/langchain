from typing import List

from pydantic import BaseModel, Field


class Source(BaseModel):
    """Schema for the source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for the agent response with answers and sources"""

    answer: str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of source used to generate the answer"
    )
