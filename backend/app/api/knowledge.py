
from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.knowledge import AskRequest
from app.services.knowledge_service import (
    ingest_document,
    answer_question
)

router = APIRouter(
    prefix="/api/v1/knowledge",
    tags=["Knowledge"]
)


@router.post("/upload")
def upload_knowledge_document(file: UploadFile = File(...)):
    filename = file.filename or ""

    if not filename.lower().endswith((".pdf", ".docx", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported."
        )

    content = file.file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum document size is 10 MB."
        )

    try:
        chunks = ingest_document(filename, content)

        return {
            "message": "Document indexed successfully",
            "filename": filename,
            "chunks_indexed": chunks
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Document processing failed."
        )


@router.post("/ask")
def ask_company_knowledge(request: AskRequest):
    try:
        return answer_question(request.question)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the question right now."
        )
