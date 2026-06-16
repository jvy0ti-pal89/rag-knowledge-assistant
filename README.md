# 🤖 RAG Knowledge Assistant

A powerful Retrieval-Augmented Generation (RAG) Knowledge Assistant built with **FastAPI**, **LangChain**, **ChromaDB**, and **Google Gemini**. Upload any documents and chat with them intelligently!

## 📋 Features

✅ **Document Upload Support** - Upload PDF documents of any type  
✅ **Smart Embeddings** - Uses Google's Gemini Embedding model  
✅ **Vector Storage** - ChromaDB for efficient document retrieval  
✅ **Real-time Streaming** - Stream responses as they're generated  
✅ **Modern LLM** - Powered by Gemini 2.5 Flash (Fast & Free-tier eligible)  
✅ **Context-Aware Answers** - Answers based only on uploaded documents  
✅ **User-Friendly Interface** - Streamlit frontend for easy interaction  

## 🎯 How It Works

```
📄 Upload Documents → 📊 Extract Text → 🔢 Create Embeddings → 💾 Store in ChromaDB → 🤖 Answer Questions
```

1. **Ingestion** - PDF documents are loaded and split into chunks
2. **Embeddings** - Each chunk is converted to embeddings using Gemini
3. **Storage** - Embeddings are stored in ChromaDB vector database
4. **Retrieval** - When a question is asked, relevant chunks are retrieved
5. **Generation** - Retrieved chunks + question sent to Gemini for answer
6. **Streaming** - Response streamed in real-time to the user

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | FastAPI |
| **Frontend** | Streamlit |
| **LLM Framework** | LangChain (Modern LCEL) |
| **Vector Database** | ChromaDB |
| **Embeddings** | Google Gemini Embedding Model |
| **LLM** | Google Gemini 2.5 Flash |
| **PDF Processing** | PyPDF |

## 📦 Installation

### Prerequisites
- Python 3.8+
- Google Gemini API Key ([Get here](https://aistudio.google.com/app/apikey))

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/rag-knowledge-assistant.git
cd rag-knowledge-assistant
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create `.env` file**
```bash
echo GEMINI_API_KEY=your_api_key_here > .env
```

## 🚀 Usage

### Step 1: Ingest Documents
Place your PDF files in the `data/` folder, then run:
```bash
python src/ingest.py
```
This will:
- Load all PDFs from `data/` folder
- Create embeddings using Gemini
- Store them in `db_storage/` (ChromaDB)

### Step 2: Start Backend (FastAPI)
```bash
python -m uvicorn src.main:app --reload
```
API will be available at: `http://127.0.0.1:8000`

### Step 3: Start Frontend (Streamlit)
In a new terminal:
```bash
streamlit run src/app.py
```
UI will open at: `http://localhost:8501`

### Step 4: Ask Questions
Type any question about your documents in the Streamlit interface and get instant answers!

## 📁 Project Structure

```
rag-knowledge-assistant/
├── src/
│   ├── main.py        # FastAPI backend with RAG chain
│   ├── app.py         # Streamlit frontend
│   ├── ingest.py      # Document ingestion pipeline
│   └── __init__.py
├── data/              # Place PDF files here
├── db_storage/        # ChromaDB vector store (auto-created)
├── requirements.txt   # Python dependencies
├── .env              # API keys (create this)
└── README.md         # This file
```

## 🔧 API Endpoints

### POST `/chat`
Submit a question and receive a streaming response.

**Request:**
```json
{
  "question": "What is mentioned in the documents?"
}
```

**Response:**
Streams text content as server-sent events.

## 🎮 Example Workflow

```bash
# 1. Put your PDFs in data/ folder
cp /path/to/document.pdf data/

# 2. Process documents
python src/ingest.py
# Output: "Success! 45 text chunks stored locally inside './db_storage'"

# 3. Start backend
python -m uvicorn src.main:app --reload
# Output: "RAG Knowledge Assistant: Gemini 2.5 Backend Ready ✨"

# 4. Start frontend (new terminal)
streamlit run src/app.py

# 5. Open browser and chat! 🚀
```

## 🧠 Key Design Decisions

- **Document-Agnostic**: Works with any type of document (recipes, research papers, manuals, etc.)
- **Streaming Response**: Real-time token generation for better UX
- **Similarity Search**: Retrieves top 4 most relevant chunks per query
- **Chunk Size**: 1000 tokens with 100 token overlap for context preservation
- **Modern LangChain**: Uses LCEL (LangChain Expression Language) for cleaner code

## 🔑 Environment Variables

```
GEMINI_API_KEY=your_google_gemini_api_key
```

## 📊 Performance Notes

- **Embedding Time**: ~1-2 minutes for 50 pages (depends on API rate limits)
- **Query Response**: ~2-5 seconds (streaming from first token)
- **Storage**: ~10MB per 1000 pages (approximate)

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `GEMINI_API_KEY not found` | Create `.env` file with your API key |
| `Vector database folder missing` | Run `python src/ingest.py` first |
| `No PDFs found in data folder` | Place PDF files in `data/` directory |
| `Connection refused (8000)` | Ensure FastAPI backend is running |

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ using FastAPI, LangChain, ChromaDB, and Google Gemini**
