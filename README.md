# CyberLex PK

AI powered legal assistant for Pakistani Cyber Law built with FastAPI, LangGraph, LangChain, PostgreSQL and Docker.

## Features
- Ask questions about Pakistani Cyber Law
- Accurate answers from official legal documents
- Conversation memory with session management
- Document upload and RAG based search
- Monitored with LangSmith
- Dockerized for easy deployment

## Tech Stack
- FastAPI
- LangGraph
- LangChain
- Ollama (mistral)
- PostgreSQL
- FAISS
- HuggingFace Embeddings
- LangSmith
- Docker

## Installation

1. Clone the repository
```bash
git clone https://github.com/ghulam06mustafa/cyberlexpk.git
```

2. Create virtual environment
```bash
cd backend
python -m venv cyberlexpk
cyberlexpk\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Setup .env file

5. Pull Ollama model
```bash
ollama pull mistral
```

6. Run with Docker
```bash
docker-compose up --build
```

Or run locally
```bash
uvicorn main:app --reload
```

7. Open frontend/index.html in browser

## Disclaimer
This tool is for information purposes only and does not constitute legal advice. Always consult a qualified lawyer for legal matters.

## Author
Ghulam Mustafa
AI Engineer | Data Scientist | 12+ Years IT Experience
[LinkedIn](https://www.linkedin.com/in/ghulam-mustafa-90133067/)
[GitHub](https://github.com/ghulam06mustafa)
