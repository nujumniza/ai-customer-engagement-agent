
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.agent import AgentChatRequest, AgentChatResponse
from app.agent.graph import run_agent

router = APIRouter(
    prefix="/api/v1/agent",
    tags=["AI Agent"],
)


@router.post("/chat", response_model=AgentChatResponse)
def agent_chat(
    request: AgentChatRequest,
    db: Session = Depends(get_db),
):
    return run_agent(
        question=request.message,
        db=db,
        session_id=request.session_id,
    )
