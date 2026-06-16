import os
from dotenv import load_dotenv
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# Load environment variables from .env
load_dotenv()



def run_ingestion():
    # Ensure a 'data' folder exists
    if not os.path.exists("./data"):
        os.makedirs("./data")
        print("Created a './data' folder. Please put your PDF files inside it and run this script again.")
        return

    print("--- Loading PDF Documents ---")
    loader = DirectoryLoader('./data', glob="./*.pdf", loader_cls=PyPDFLoader)
    docs = loader.load()
    
    if not docs:
        print("No PDFs found in the './data' folder. Add a file to test!")
        return

    print("--- Splitting Text into Chunks ---")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    splits = text_splitter.split_documents(docs)
    
    print("--- Creating Embeddings & Saving Vector DB ---")
    # Using Gemini's text embedding model
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    
    Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./db_storage"
    )
    print(f"Success! {len(splits)} text chunks stored locally inside './db_storage'")

if __name__ == "__main__":
    run_ingestion()