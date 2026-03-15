# Financial Document Management with RAG

This project implements a FastAPI backend for managing financial documents and performing semantic search using a Retrieval-Augmented Generation (RAG) pipeline.

## Features

- FastAPI REST APIs
- Financial document upload
- PDF text extraction
- Semantic search using Sentence Transformers
- FAISS vector database
- RBAC model for role-based access

## Architecture

User Query
→ Embedding Model
→ Vector Search (FAISS)
→ Retrieve relevant document chunks

## Run Project

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn app.main:app --reload

Open Swagger:

http://127.0.0.1:8000/docs