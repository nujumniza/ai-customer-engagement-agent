
from pydantic import BaseModel, ConfigDict, Field


class ConversationCreate(BaseModel):
    session_id: str = Field(min_length=10, max_length=100)


class MessageCreate(BaseModel):
    conversation_id: int
    content: str = Field(min_length=1, max_length=5000)


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    content: str


class ConversationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    session_id: str
    status: str


class ChatHistoryResponse(BaseModel):
    conversation_id: int
    messages: list[MessageResponse]
