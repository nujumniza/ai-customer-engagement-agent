from pydantic import ValidationError

from app.agent.data_extractor import extract_customer_details
from app.agent.enquiry_tools import get_missing_fields, create_enquiry
from app.services.agent_session_service import (
    get_or_create_agent_session,
    update_agent_session,
    get_collected_data,
)


def detect_enquiry_intent(message, current_intent):
    if current_intent in ["sales", "support"]:
        return current_intent

    text = message.lower()

    support_words = [
        "not working", "fault", "repair", "malfunction",
        "technical issue", "technical support",
        "maintenance", "service request",
    ]

    sales_words = [
        "quote", "quotation", "price", "pricing",
        "purchase", "buy", "installation",
        "interested", "need an anpr", "need cctv",
    ]

    if any(word in text for word in support_words):
        return "support"

    if any(word in text for word in sales_words):
        return "sales"

    return "unknown"


def is_confirmation(message):
    return message.strip().lower() in [
        "yes", "yes please", "confirm", "confirmed",
        "submit", "submit it", "correct",
    ]


def is_rejection(message):
    return message.strip().lower() in [
        "no", "no thanks", "not correct",
        "don't submit", "do not submit",
    ]


def format_confirmation_preview(intent, data):
    fields = {
        "customer_name": "Name",
        "email": "Email",
        "phone": "Phone",
        "company": "Company",
        "requirements": "Requirements",
        "system_name": "Affected system",
        "location": "Location",
        "issue_description": "Issue description",
    }

    lines = ["Please review your details:"]

    for field, label in fields.items():
        value = data.get(field)
        if value and str(value).strip():
            lines.append(f"{label}: {value}")

    lines.append("")
    lines.append("Reply YES to submit, or tell me what you would like to correct.")

    return "\n".join(lines)


def process_enquiry(db, session_id, message):
    session = get_or_create_agent_session(db, session_id)
    existing_data = get_collected_data(session)

    # Prevent a previously submitted request from being submitted again.
    if session.status == "submitted":
        return {
            "answer": "This enquiry has already been submitted. It cannot be submitted again in this conversation.",
            "intent": session.intent,
            "needs_human": False,
            "record_id": None,
            "confirmation_preview": None,
        }

    # Handle customer confirmation.
    if session.status == "awaiting_confirmation":
        if is_confirmation(message):
            try:
                result = create_enquiry(db, session.intent, existing_data)

                if result["success"]:
                    update_agent_session(
                        db,
                        session,
                        session.intent,
                        existing_data,
                        "submitted",
                    )

                    return {
                        "answer": (
                            f"{result['message']} "
                            f"Your reference number is {result['record_id']}."
                        ),
                        "intent": session.intent,
                        "needs_human": False,
                        "record_id": result["record_id"],
                        "confirmation_preview": None,
                    }

            except ValidationError:
                return {
                    "answer": (
                        "Some details need correction. "
                        "Please provide a valid email address and check your information."
                    ),
                    "intent": session.intent,
                    "needs_human": False,
                    "record_id": None,
                    "confirmation_preview": None,
                }

        if is_rejection(message):
            return {
                "answer": "No problem. Tell me which details you would like to correct.",
                "intent": session.intent,
                "needs_human": False,
                "record_id": None,
                "confirmation_preview": None,
            }

    # Identify the enquiry type.
    intent = detect_enquiry_intent(message, session.intent)

    if intent == "unknown":
        return {
            "answer": (
                "I can help with product enquiries and technical support. "
                "Are you looking for a new solution or help with an existing system?"
            ),
            "intent": "unknown",
            "needs_human": False,
            "record_id": None,
            "confirmation_preview": None,
        }

    # Extract information from the latest message.
    updated_data = extract_customer_details(
        message,
        intent,
        existing_data,
    )

    missing = get_missing_fields(intent, updated_data)

    status = "collecting" if missing else "awaiting_confirmation"

    update_agent_session(
        db,
        session,
        intent,
        updated_data,
        status,
    )

    if missing:
        questions = {
            "customer_name": "May I have your full name?",
            "email": "What is your email address?",
            "requirements": "Could you describe the solution you need?",
            "issue_description": "Please describe the technical issue.",
        }

        return {
            "answer": questions.get(
                missing[0],
                f"Could you provide your {missing[0].replace('_', ' ')}?",
            ),
            "intent": intent,
            "needs_human": False,
            "record_id": None,
            "confirmation_preview": None,
        }

    # Display the collected information before submission.
    preview = format_confirmation_preview(intent, updated_data)

    return {
        "answer": preview,
        "intent": intent,
        "needs_human": False,
        "record_id": None,
        "confirmation_preview": preview,
    }