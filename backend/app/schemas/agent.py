from pydantic import BaseModel, Field


class AgentChatRequest(BaseModel):
    session_id: str = Field(min_length=10, max_length=100)
    message: str = Field(min_length=1, max_length=5000)


class AgentChatResponse(BaseModel):
    answer: str
    intent: str
    needs_human: bool = False
    record_id: int | None = None
    confirmation_preview: str | None = None