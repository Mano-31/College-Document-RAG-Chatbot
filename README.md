# College Document RAG Chatbot

**Developed by: Manogaran P.**

## Project Overview

The College Document RAG Chatbot is an AI-powered application that allows users to upload college PDF documents and ask questions based on their content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers using a Large Language Model.

## 🚀 Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ai-fraud-detection-financial-risk.streamlit.app/)

👉 **Live Dashboard:** [College Document RAG Chatbot](https://college-document-rag-chatbot.streamlit.app/)

## Features

- Upload multiple college PDF documents.
- Extract text from PDF files.
- Split documents into smaller text chunks.
- Generate semantic embeddings.
- Store and retrieve vectors using FAISS.
- Generate answers using Groq LLM.
- Display relevant source documents and page numbers.
- Interactive chatbot interface using Streamlit.

## Technologies Used

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- FAISS
- Groq API
- Llama 3.3
- NumPy

## Project Structure

```text
College_Document_RAG_Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── data/
│   └── college_documents/
│
└── src/
    ├── __init__.py
    ├── document_processor.py
    ├── vector_store.py
    └── rag_chain.py
```

## Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/Mano-31/College-Document-RAG-Chatbot.git
```

### 2. Navigate to Project Folder

```bash
cd College-Document-RAG-Chatbot
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key
```

### 7. Run Application

```bash
streamlit run app.py
```

## RAG Workflow

1. Upload college PDF documents.
2. Extract text using PyPDF.
3. Split text into overlapping chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in FAISS.
6. Retrieve relevant information based on user questions.
7. Generate answers using Groq Llama 3.3.
8. Display answers with supporting source information.

## Author

**Manogaran P.**

GitHub: https://github.com/Mano-31
