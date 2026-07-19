# AI-Powered Sports Quiz Generator

## Features

- Sports selection
- Difficulty-based quiz generation
- Gemini LLM integration
- ChromaDB vector search
- Web search integration
- RAG-based generation


## Architecture

User Input
     |
     ↓
Streamlit Dashboard
     |
     ↓
Web Search + ChromaDB
     |
     ↓
Retrieved Context
     |
     ↓
Gemini LLM
     |
     ↓
Quiz Generator


## Tech Stack

Frontend:
Streamlit

LLM:
Google Gemini

Vector Database:
ChromaDB

Embeddings:
Google Embeddings

Language:
Python


## Installation

pip install -r requirements.txt


## Run

streamlit run app.py
