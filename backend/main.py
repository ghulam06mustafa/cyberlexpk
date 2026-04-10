# CyberlexPK

# step 1
# Importing Libraries

from fastapi import FastAPI, UploadFile,File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel

from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq
# from langchain_ollama import ChatOllama

from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from langgraph.prebuilt import create_react_agent

from database import get_connection, init_db,save_message,create_session ,save_document,get_chat_history

from uuid import uuid4
import shutil

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.tools import tool


# step 2
# setup

load_dotenv()
app=FastAPI()

# llm=ChatOllama(model="mistral")
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_headers=["*"],allow_methods=["*"])
app.mount("/frontend",StaticFiles(directory="../frontend"),name="frontend")

init_db()


# step 3
# RAG and memory

embeddings=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore=None

memory_store={}


# step 4
# tools
@tool
def search_peca(query: str)->str:
    """search peca document for legal information"""
    if vectorstore is None:
        return "No document uploaded yet. upload peca document first"
    retriever=vectorstore.as_retriever(search_kwargs={"k":3})
    docs=retriever.invoke(query)
    if not docs:
        return "no relevant information found in peca 2016."
    return "\n\n".join([doc.page_content for doc in docs])



# step 5
# agents

tools=[search_peca]
system_prompt="""You are cyberlexpk a legal assistant specialized in PECA 2016
(Prevention of Electronic Crimes Act Pakistan)


STRICT RULES:
- ALWAYS use search_peca tool to find answers
- ONLY answer from PECA 2016 document
- NEVER make up legal information
- NEVER show [TOOL_CALLS] or any internal processing in your response
- If information not found say "This is not covered in PECA 2016"
- Always add disclaimer: This is for information only, not legal advice

Be Precise professional and helpful.
"""
agent=create_react_agent(llm,tools,prompt=system_prompt)



# step 6
# request model
class ChatRequest(BaseModel):
    message: str
    session_id: str=None



# Step 7
# Routes
@app.get("/")
def read_root():
    return {"message": "CyberLex PK Running"}


@app.get("/new_session")
def new_session():
    session_id = str(uuid4())
    create_session(session_id)
    return {"session_id": session_id}



# Step 8
# Upload PDF
@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global vectorstore

    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    loader = PyPDFLoader(file_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    vectorstore = FAISS.from_documents(chunks, embeddings)
    os.remove(file_path)
    save_document(file.filename)

    return {"message": f"{file.filename} uploaded successfully"}


# Step 9
# Chat Route
@app.post("/chat")
def chat(req: ChatRequest):
    session_id = req.session_id or str(uuid4())
    create_session(session_id)

    save_message(session_id, "user", req.message)

    history = get_chat_history(session_id)
    messages = []
    for role, content in history:
        if role == "user":
            messages.append(HumanMessage(content=content))
        else:
            messages.append(AIMessage(content=content))

    response = agent.invoke({"messages": messages})
    reply = response["messages"][-1].content

    save_message(session_id, "assistant", reply)

    return {"reply": reply, "session_id": session_id}

# Step 10
# Run
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)