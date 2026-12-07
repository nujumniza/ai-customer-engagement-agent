
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.chat import (
    ConversationCreate,
    ConversationResponse,
    MessageCreate,
    MessageResponse,
    ChatHistoryResponse,
)
from app.services.chat_service import (
    create_conversation,
    save_message,
    get_conversation,
    get_messages,
)

router = APIRouter(prefix="/api/v1", tags=["Chat"])


@router.post("/sessions", response_model=ConversationResponse)
def start_conversation(
    request: ConversationCreate,
    db: Session = Depends(get_db)
):
    existing = (
        db.query(__import__(
            "app.models", fromlist=["Conversation"]
        ).Conversation)
        .filter_by(session_id=request.session_id)
        .first()
    )

    if existing:
        return existing

    return create_conversation(db, request.session_id)


@router.post("/messages", response_model=MessageResponse)
def add_message(
    request: MessageCreate,
    db: Session = Depends(get_db)
):
    conversation = get_conversation(db, request.conversation_id)

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return save_message(
        db,
        request.conversation_id,
        "user",
        request.content
    )


@router.get(
    "/conversations/{conversation_id}",
    response_model=ChatHistoryResponse
)
def conversation_history(
    conversation_id: int,
    db: Session = Depends(get_db)
):
    conversation = get_conversation(db, conversation_id)

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return {
        "conversation_id": conversation_id,
        "messages": get_messages(db, conversation_id)
    }
