# Conversational AI Sales & Support Agent

### RAG-Powered Business Knowledge Assistant & Enquiry Automation

An AI-powered conversational application designed to help businesses automate customer interactions, answer questions using their internal knowledge base, capture sales enquiries, and manage technical support requests.

The application combines Retrieval-Augmented Generation (RAG), Large Language Models (LLMs), and agentic workflow orchestration to provide context-aware responses and structured customer enquiry handling.

## Key Features

- **AI-Powered Knowledge Assistant:** Answers business-related questions using uploaded PDF, DOCX and TXT documents.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document content using semantic similarity search before generating responses.
- **Conversational Sales Automation:** Collects customer details and sales requirements through multi-turn conversations.
- **Technical Support Enquiry Handling:** Collects and validates customer support information.
- **Agentic Workflow Orchestration:** Uses LangGraph to classify user intent and route requests through appropriate workflows.
- **Structured Information Extraction:** Uses LLM-based extraction to identify customer details from natural language.
- **Customer Confirmation:** Displays collected information for customer approval before database submission.
- **Session Management:** Maintains conversation and enquiry state across multiple interactions.
- **Data Persistence:** Stores confirmed sales leads and support requests in SQLite.
- **Safe Response Handling:** Provides fallback responses and escalation when relevant knowledge is unavailable or claims cannot be verified.

## Technology Stack

| Component | Technology |
|---|---|
| Backend API | Python, FastAPI |
| AI Workflow | LangGraph |
| LLM | Groq API – GPT-OSS 120B |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| RAG | LangChain Text Splitters |
| Data Validation | Pydantic |
| Database | SQLite, SQLAlchemy |
| Document Processing | PyPDF, python-docx |

## Architecture Overview

1. Customer submits a message through the API.
2. FastAPI validates the request.
3. LangGraph classifies the intent and selects the appropriate workflow.
4. Knowledge questions are processed through document retrieval and RAG.
5. Sales and support enquiries follow structured information collection workflows.
6. Customer details are validated and presented for confirmation.
7. Confirmed enquiries are stored in SQLite.
8. The application returns an answer, confirmation request, or safe escalation response.

## AI Concepts
