import os
from fastapi import FastAPI, HTTPException 
from fastapi.responses import StreamingResponse
import asyncio
from pydantic import BaseModel
from operator import itemgetter
from dotenv import load_dotenv

# Modern LCEL Imports (Bypassing langchain.chains entirely)
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI 
from langchain_chroma import Chroma

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found in .env")

app = FastAPI(title="RAG Knowledge Assistant API")
DB_DIRECTORY = "./db_storage"
app_state = {"rag_chain": None}

class QueryRequest(BaseModel):
    question: str

@app.on_event("startup")
def initialize_rag():
    if not os.path.exists(DB_DIRECTORY):
        print("Warning: Vector database folder missing. Run 'python ingest.py' first.")
        return
        
    # Connect using the same embedding model
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_db = Chroma(persist_directory=DB_DIRECTORY, embedding_function=embeddings)
    
    # Using Gemini 2.5 Flash (Fast and falls under the free-tier)
    llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash", temperature=0)
    
    # Configure prompt structure required by modern LangChain
    system_prompt = """
You are a helpful AI assistant.

Answer only from the provided context.

If the answer is not present in the context,
say: "I couldn't find that information in the documents."

Context:
{context}
"""
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{question}"),
    ])

    # 1. Setup your retriever from your vector database
    retriever = vector_db.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}  # Retrieve top 4 relevant chunks)
    )
    # 2. Helper function to format the retrieved documents into plain text
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    # 3. Combine everything into a modern LCEL chain
    # This completely replaces create_stuff_documents_chain and create_retrieval_chain
    app_state["rag_chain"] = (

        {
        "context": itemgetter("input") | retriever | format_docs, 
        "question": itemgetter("input")
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    print("RAG Knowledge Assistant: Gemini 2.5 Backend Ready ✨")

@app.post("/chat")
async def chat_endpoint(request: QueryRequest):
    rag_chain = app_state.get("rag_chain")
    if not rag_chain:
        raise HTTPException(status_code=503, detail="RAG system offline.")
    
    async def token_generator():
        try:
            # astream_events handles real-time visual token drops safely
            async for event in rag_chain.astream_events({"input": request.question}, version="v2"):
                kind = event["event"]
                # Capture tokens exactly when the LLM outputs them
                if kind == "on_chat_model_stream":
                    content = event["data"]["chunk"].content
                    if content:
                        yield content
                        await asyncio.sleep(0.005)
        except Exception as e:
            yield f"\n[Streaming Error: {str(e)}]"

    return StreamingResponse(token_generator(), media_type="text/event-stream")