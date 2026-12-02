 <div align="center">

<img src="assets/rag-banner.png" width="100%" alt="Local RAG AI Question Answering System"/>

# 🚀 LOCAL RAG — AI QUESTION ANSWERING SYSTEM

### Retrieval-Augmented Generation | Generative AI | AI Engineering

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge)](https://ollama.com/)
[![BGE-M3](https://img.shields.io/badge/BGE--M3-Embedding-blueviolet?style=for-the-badge)](https://huggingface.co/BAAI/bge-m3)
[![Llama](https://img.shields.io/badge/Llama_3.2-0467DF?style=for-the-badge)](https://ollama.com/library/llama3.2)
[![RAG](https://img.shields.io/badge/RAG-Architecture-purple?style=for-the-badge)](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)

**A locally running AI-powered Question Answering System using Retrieval-Augmented Generation (RAG).**

</div>

---

## 📌 Project Overview

Local RAG is a Retrieval-Augmented Generation application developed using Python, Ollama, BGE-M3 embeddings, and Llama 3.2.

The system processes video transcript data, converts text into vector embeddings, retrieves relevant information using cosine similarity, and generates context-aware answers using a locally running Large Language Model (LLM).

Instead of searching through entire documents, the system identifies the most relevant text chunks and provides them as context to the LLM to generate meaningful responses.

## 🎯 Project Objectives

- Build a local Retrieval-Augmented Generation pipeline.
- Generate semantic embeddings from video transcripts.
- Implement similarity-based information retrieval.
- Store and reuse embeddings efficiently.
- Generate contextual answers using a local LLM.
- Understand the practical implementation of Generative AI and RAG systems.

---

## 🏗️ System Architecture

```text
                 VIDEO TRANSCRIPTS
                        |
                        ▼
                  JSON DOCUMENTS
                        |
                        ▼
                   TEXT CHUNKING
                        |
                        ▼
                  BGE-M3 EMBEDDINGS
                        |
                        ▼
                 BATCH PROCESSING
                        |
                        ▼
                 JOBLIB STORAGE
                        |
                        ▼
                   USER QUESTION
                        |
                        ▼
               QUESTION EMBEDDING
                        |
                        ▼
                COSINE SIMILARITY
                        |
                        ▼
                 TOP 3 RETRIEVAL
                        |
                        ▼
                 CONTEXT + PROMPT
                        |
                        ▼
                 LLAMA 3.2 (OLLAMA)
                        |
                        ▼
                  FINAL AI ANSWER
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Ollama | Local LLM execution |
| BGE-M3 | Text embedding generation |
| Llama 3.2 | Contextual answer generation |
| Pandas | DataFrame management |
| NumPy | Numerical computation |
| Scikit-learn | Cosine similarity |
| Joblib | Embedding DataFrame storage |
| JSON | Transcript and chunk storage |
| Requests | Ollama API communication |

---

## ⚙️ Core Features

### 1. Document Processing
- Reads video transcript data from JSON files.
- Processes transcript chunks.
- Maintains chunk metadata and identifiers.

### 2. Embedding Generation
- Uses BGE-M3 embedding model through Ollama.
- Converts text chunks into numerical vector representations.
- Processes embeddings in batches of 5 to handle larger inputs.

### 3. Embedding Persistence
- Stores generated embeddings in a Pandas DataFrame.
- Uses Joblib to save the DataFrame locally.
- Loads previously generated embeddings to avoid unnecessary regeneration.

### 4. Semantic Search
- Converts user queries into embeddings.
- Calculates cosine similarity between query and document vectors.
- Retrieves the top 3 most relevant chunks.

### 5. LLM Inference
- Uses Llama 3.2 through Ollama.
- Passes retrieved information as context.
- Generates natural-language answers based on the retrieved content.

---

## 📂 Project Structure

```text
RAG/
│
├── assets/
│   └── rag-banner.png
│
├── jsons/
│   └── video transcript JSON files
│
├── create_chunks.py
│
├── reads_chunks.py
│
├── process_incoming.py
│
├── prompt.txt
│
├── response.txt
│
├── embeddings_df.joblib
│
├── output.json
│
├── .gitignore
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| create_chunks.py | Creates text chunks from source data |
| reads_chunks.py | Generates and stores embeddings |
| process_incoming.py | Handles queries, retrieval and LLM inference |
| prompt.txt | Stores the LLM prompt template |
| response.txt | Stores generated response content |
| embeddings_df.joblib | Stores the embedding DataFrame |
| jsons/ | Contains transcript JSON files |
| assets/ | Contains README visual assets |

---

## 💻 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RAG
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install requests numpy pandas scikit-learn joblib
```

### Step 4: Install Ollama

Download and install Ollama:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

### Step 5: Download Required Models

Download the BGE-M3 embedding model:

```bash
ollama pull bge-m3
```

Download the Llama 3.2 generation model:

```bash
ollama pull llama3.2
```

Verify downloaded models:

```bash
ollama list
```

---

## ▶️ How to Run the Project

### Step 1: Generate Text Chunks

```bash
python create_chunks.py
```

This prepares the transcript data for embedding generation.

### Step 2: Generate Embeddings

```bash
python reads_chunks.py
```

This script:

1. Reads JSON transcript files.
2. Generates BGE-M3 embeddings.
3. Processes text in batches.
4. Creates a Pandas DataFrame.
5. Saves the DataFrame using Joblib.

The generated file:

```text
embeddings_df.joblib
```

### Step 3: Run the Question Answering System

```bash
python process_incoming.py
```

Enter your question:

```text
Ask a Question: What is CSS Box Model?
```

### Step 4: Get the Answer

The application:

1. Generates the question embedding.
2. Calculates cosine similarity.
3. Retrieves the top 3 relevant chunks.
4. Passes the retrieved context to Llama 3.2.
5. Generates a contextual answer.

---

## 📊 Retrieval Method

This project uses Cosine Similarity to identify relevant document chunks.

The mathematical formula:

\[
\text{Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Where:

- A = User query embedding
- B = Document chunk embedding
- Higher similarity indicates greater vector similarity.

The system ranks the retrieved chunks and selects the top 3 results.

---

## ⚡ Performance & Storage Optimization

The project implements batch embedding generation and Joblib-based persistence.

**Batch Processing**
- Embedding batch size: 5
- Processes multiple text chunks in smaller batches.
- Helps avoid oversized API requests.

**Joblib Persistence**
- Saves the generated embedding DataFrame.
- Reuses stored embeddings on subsequent runs.
- Avoids unnecessary embedding generation when the source data has not changed.

---

## 🔮 Future Improvements

- [ ] Integrate FAISS vector database.
- [ ] Build a Streamlit-based interactive interface.
- [ ] Add PDF and DOCX document support.
- [ ] Implement conversation memory.
- [ ] Add source citations for retrieved information.
- [ ] Implement advanced retrieval and reranking.
- [ ] Add multi-document question answering.
- [ ] Improve retrieval performance for larger datasets.

---

## 🎓 Key Learning Outcomes

Through this project, I explored and implemented:

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Text Embeddings
- Semantic Search
- Vector Similarity
- Cosine Similarity
- Prompt Engineering
- Local LLM Deployment
- API Integration
- Data Persistence using Joblib

---

## 👨‍💻 Author

**Developed as a hands-on Generative AI and AI Engineering project.**

Interested in Data Science, Machine Learning, Generative AI, and AI Engineering.

---

<div align="center">

### ⚡ LOCAL RAG — Turning Documents into Intelligent Answers

**Built with Python | Ollama | BGE-M3 | Llama 3.2**

</div>#   R A G - I n t e l l i g e n c e - E n g i n e  
 