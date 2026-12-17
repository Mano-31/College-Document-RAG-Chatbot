# College Document RAG Chatbot

A Retrieval-Augmented Generation (RAG) application that lets users ask questions about uploaded college PDF documents. It extracts PDF text, splits it into chunks, creates semantic embeddings, retrieves relevant passages using FAISS, and generates a grounded answer using the Groq API.

## Features
- Upload multiple college PDF documents
- Extract text page-by-page with source and page metadata
- Split text into overlapping chunks
- Generate sentence embeddings with Sentence Transformers
- Retrieve relevant chunks using FAISS similarity search
- Generate answers using Groq-hosted Llama 3.3
- Display supporting source passages and page numbers

## Technology stack
- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- Groq API (Llama 3.3)
- NumPy

## Project structure

```text
College_Document_RAG_Chatbot/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
│   └── college_documents/
│       └── .gitkeep
└── src/
    ├── __init__.py
    ├── document_processor.py
    ├── vector_store.py
    └── rag_chain.py
```

## Setup (Windows)

1. Install Python 3.10 or 3.11 and Git.
2. Open Command Prompt or VS Code terminal inside this project folder.
3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Create a `.env` file by copying `.env.example`, then add your own Groq API key:

```env
GROQ_API_KEY=your_actual_api_key
```

Never upload `.env` or expose your API key on GitHub.

6. Run the application:

```bash
streamlit run app.py
```

7. In the browser, upload college PDF documents and click **Process documents**.

## How the RAG workflow works

1. **Document ingestion:** User uploads PDF files.
2. **Text extraction:** PyPDF extracts text and preserves page numbers.
3. **Chunking:** Text is divided into overlapping chunks.
4. **Embedding:** Sentence Transformers converts each chunk into a vector.
5. **Indexing:** FAISS stores vectors for similarity search.
6. **Retrieval:** The question is embedded and the most relevant chunks are retrieved.
7. **Generation:** Groq Llama 3.3 generates an answer using retrieved context only.
8. **Source display:** The UI shows source filenames and page numbers.

## Important limitations
- This starter version extracts selectable PDF text. Scanned/image-only PDFs need OCR support.
- The index is created in memory when documents are processed and is not persisted after restarting the app.
- A Groq API key and internet connection are required for answer generation.
- Always verify answers against the original college documents. The model can still make mistakes.

## Suggested improvements
- Add OCR for scanned PDFs.
- Save and reload the FAISS index.
- Add document deletion and separate user sessions.
- Add chat history export.
- Add stronger retrieval evaluation and feedback collection.
- Add a deployment configuration.

## Resume description (use only after you have run, tested, and understood the project)

**College Document RAG Chatbot:** Built a Streamlit-based document question-answering application using Retrieval-Augmented Generation. Implemented PDF text extraction, overlapping chunking, Sentence Transformer embeddings, FAISS similarity retrieval, and Groq LLM-based answer generation with source-page references.

## Before publishing
Replace sample/test PDFs with documents you are permitted to use. Add screenshots, explain your own contributions, test multiple questions, and mention limitations honestly. Do not claim features you have not implemented.
