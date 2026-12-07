
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from uuid import uuid4

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
from docx import Document
from groq import Groq
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import settings


CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "hani_company_knowledge"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


@lru_cache
def get_collection():
    client = chromadb.PersistentClient(path=CHROMA_PATH)

    embedding_function = SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function,
        metadata={"hnsw:space": "cosine"}
    )


def extract_document_text(filename: str, content: bytes):
    extension = Path(filename).suffix.lower()
    pages = []

    if extension == ".pdf":
        reader = PdfReader(BytesIO(content))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append((page_number, text))

    elif extension == ".docx":
        document = Document(BytesIO(content))
        text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

        if text.strip():
            pages.append((1, text))

    elif extension == ".txt":
        text = content.decode("utf-8", errors="replace")

        if text.strip():
            pages.append((1, text))

    else:
        raise ValueError("Only PDF, DOCX and TXT files are supported.")

    if not pages:
        raise ValueError(
            "No readable text was found in this document."
        )

    return pages


def ingest_document(filename: str, content: bytes):
    pages = extract_document_text(filename, content)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
        add_start_index=True
    )

    documents = []
    metadatas = []
    ids = []

    for page_number, page_text in pages:
        chunks = splitter.split_text(page_text)

        for chunk in chunks:
            documents.append(chunk)
            metadatas.append({
                "source": Path(filename).name,
                "page": page_number
            })
            ids.append(str(uuid4()))

    collection = get_collection()

    source_name = Path(filename).name

    # Replace the previous indexed version if this file is uploaded again.
    collection.delete(where={"source": source_name})

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    return len(documents)


def retrieve_knowledge(question: str, top_k: int = 4):
    collection = get_collection()

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[question],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved.append({
            "content": document,
            "source": metadata.get("source", "Unknown"),
            "page": metadata.get("page"),
            "distance": distance
        })

    return retrieved



def answer_question(question: str):
    from app.agent.graph import run_agent

    return run_agent(question)
