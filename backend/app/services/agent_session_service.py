
import json

from sqlalchemy.orm import Session

from app.models.agent_session import AgentSession


def get_or_create_agent_session(db: Session, session_id: str):
    session = (
        db.query(AgentSession)
        .filter(AgentSession.session_id == session_id)
        .first()
    )

    if session:
        return session

    session = AgentSession(session_id=session_id)
    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def update_agent_session(
    db: Session,
    session: AgentSession,
    intent: str,
    collected_data: dict,
    status: str = "active"
):
    session.intent = intent
    session.collected_data = json.dumps(collected_data)
    session.status = status

    db.commit()
    db.refresh(session)

    return session


def get_collected_data(session: AgentSession):
    try:
        return json.loads(session.collected_data or "{}")
    except json.JSONDecodeError:
        return {}
