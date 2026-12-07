# AI Customer Engagement & Support Agent

**Independent AI Application Development Portfolio Project**

A prototype AI customer-engagement system demonstrating document-grounded question answering, agentic workflow orchestration, multi-turn conversations, structured information extraction and controlled business actions.

> **Portfolio disclaimer:** This is an independently developed AI application prototype designed for general business customer engagement and support. It uses fictional sample company information for testing and is not connected to any live business system.

## Project Overview

The application demonstrates how an AI assistant can handle two broad categories of customer interactions:

1. **Knowledge assistance:** Answer questions using information retrieved from uploaded company documents.
2. **Business workflows:** Collect and validate customer information for sales enquiries and technical support requests, obtain confirmation, and store the resulting records.

The system uses LangGraph to orchestrate the workflows, a Retrieval-Augmented Generation (RAG) pipeline for knowledge assistance, and SQLite for persistent application data.

## Technology Stack

| Component           | Technology                               |
| ------------------- | ---------------------------------------- |
| Backend API         | Python, FastAPI                          |
| Request validation  | Pydantic                                 |
| LLM provider        | Groq API                                 |
| Language model      | GPT-OSS 120B                             |
| Agent orchestration | LangGraph                                |
| Embedding model     | Sentence Transformers – all-MiniLM-L6-v2 |
| Vector database     | ChromaDB                                 |
| Document processing | PyPDF, python-docx                       |
| Text chunking       | LangChain Text Splitters                 |
| Relational database | SQLite                                   |
| ORM                 | SQLAlchemy                               |

## Architecture

The application follows a workflow-oriented architecture:

- FastAPI receives and validates requests.
- LangGraph classifies the request and routes it to the appropriate workflow.
- The RAG pipeline retrieves relevant document chunks and generates grounded answers.
- Sales and support workflows extract customer details, maintain session state, validate required fields and request confirmation.
- SQLAlchemy persists conversations and enquiry records in SQLite.
- Unsupported or restricted requests receive a safe response or escalation.

## Key AI and Application Concepts

### 1. Retrieval-Augmented Generation (RAG)

The knowledge pipeline:

1. Accepts PDF, DOCX and TXT documents.
2. Extracts readable text.
3. Splits text into overlapping chunks.
4. Generates vector embeddings using Sentence Transformers.
5. Stores document chunks and metadata in ChromaDB.
6. Retrieves relevant chunks for a customer question.
7. Supplies retrieved evidence to the LLM to generate an answer.

The prototype includes a retrieval relevance threshold and a fallback when relevant evidence is unavailable.

### 2. Agentic Workflow Orchestration

LangGraph coordinates the application through nodes and conditional routing.

The workflow includes:

- Intent classification.
- Knowledge retrieval.
- LLM response generation.
- Sales enquiry processing.
- Technical support processing.
- Restricted-request handling and fallback.

### 3. Structured Information Extraction

The LLM extracts explicitly supplied customer details into structured JSON fields.

The application preserves previously collected information and uses Pydantic schemas to validate required fields and email addresses.

### 4. Multi-turn Conversation State

Each conversation uses a session identifier. The application maintains the enquiry intent, collected information and workflow status across multiple messages.

This allows the assistant to continue collecting information even when a customer provides details in separate messages.

### 5. Controlled Tool Execution

The application performs database actions only after the required information has been collected and the customer confirms submission.

It supports:

- Sales lead creation.
- Technical support request creation.
- Duplicate-submission prevention for completed sessions.

### 6. AI Safety and Fallback Controls

The prototype includes:

- Restrictions on unsupported warranty, pricing and performance claims.
- Evidence-based responses for knowledge questions.
- Fallback when relevant documents cannot be found.
- Basic prompt-injection resistance measures.
- Structured request and data validation.
- Customer confirmation before database submission.

## Example Use Cases

**Knowledge question**

A customer asks about ANPR capabilities. The system retrieves relevant information from the uploaded knowledge base and uses it to generate a response.

**Sales enquiry**

A customer requests a CCTV quotation. The assistant collects contact details and requirements, displays a confirmation preview and creates a sales lead after confirmation.

**Technical support**

A customer reports that a CCTV system is not working. The assistant collects the affected system, location, contact details and issue description, then creates a support request after confirmation.

**Unsupported claim**

A customer asks for a guaranteed ANPR accuracy percentage. The assistant avoids making an unsupported commitment and directs the customer to obtain confirmation from an authorised representative.

## Testing

The prototype was manually tested through the FastAPI interactive API documentation.

Test coverage included:

- Document upload and text extraction.
- Knowledge retrieval and grounded responses.
- Missing-information fallback.
- Sales enquiry collection and submission.
- Technical support collection and submission.
- Multi-turn session continuity.
- Customer confirmation before database writes.
- Invalid email validation.
- Duplicate-submission prevention.
- Restricted-claim handling.
- Basic prompt-injection test.
- Session isolation.

These are functional prototype tests, not a formal independent security audit or comprehensive evaluation benchmark.

## Security and Production Considerations

The prototype demonstrates selected application-level safeguards. It is not production-hardened.

Before any real customer deployment, additional controls would be required, including:

- Authentication and role-based authorization.
- Secure customer-session ownership.
- HTTPS and secure secret management.
- API rate limiting and abuse prevention.
- File content validation and malware scanning.
- Prompt-injection and malicious-document testing.
- Personal-data minimization, retention and deletion policies.
- Monitoring, audit logging and database backups.
- Calibrated retrieval thresholds and a larger evaluation dataset.
- Human escalation and operational support procedures.

The current retrieval threshold is provisional and should be calibrated using representative company documents and a labelled test set.

## Project Status

**Status:** Functional portfolio MVP; locally tested.

**Deployment:** Local development environment.

**Business data:** Fictional sample knowledge-base content.

**Production integration:** Not implemented.

## Learning and Demonstration Objectives

This project demonstrates practical understanding of:

- LLM integration and prompt design.
- Embeddings and semantic search.
- Retrieval-Augmented Generation.
- Vector databases.
- Agentic workflow orchestration.
- Structured LLM output and validation.
- Stateful multi-turn conversations.
- API and database integration.
- Human confirmation and safe fallback design.
- AI application security considerations.
