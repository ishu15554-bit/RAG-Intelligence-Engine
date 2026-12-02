 <div align="center">

<img src="assets/rag-banner.png" width="100%" alt="RAG Intelligence Engine Banner"/>

# RAG INTELLIGENCE ENGINE

### Intelligent Knowledge Retrieval & Context-Aware AI Question Answering

**Generative AI · Retrieval-Augmented Generation · AI Engineering**

<br/>

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square)](https://ollama.com/)
[![BGE-M3](https://img.shields.io/badge/BGE--M3-Embedding-7C3AED?style=flat-square)](https://huggingface.co/BAAI/bge-m3)
[![Llama 3.2](https://img.shields.io/badge/Llama_3.2-0467DF?style=flat-square)](https://ollama.com/library/llama3.2)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

<br/>

**Turn your own data into an intelligent, searchable knowledge base.**

</div>

---

## 📌 Overview

**RAG Intelligence Engine** is a locally running Retrieval-Augmented Generation (RAG) application designed to transform video transcript data into an intelligent question-answering system.

The application combines semantic search, vector embeddings, and Large Language Models (LLMs) to retrieve relevant information and generate context-aware answers.

Using **BGE-M3** for embedding generation and **Llama 3.2** for response generation through Ollama, the system enables users to interact with their own knowledge sources.

Instead of relying only on an LLM's pretrained knowledge, the system retrieves relevant information from user-provided content before generating an answer.

## ✨ Key Features

- **Local AI Inference:** Run LLMs locally using Ollama.
- **Semantic Search:** Retrieve information based on contextual similarity.
- **BGE-M3 Embeddings:** Convert text chunks into vector representations.
- **Batch Processing:** Generate embeddings in batches for efficient processing.
- **Persistent Storage:** Save and reuse embeddings using Joblib.
- **Context-Aware Responses:** Generate answers using retrieved document context.
- **Custom Knowledge Base:** Process your own video transcripts and learning materials.
- **Cosine Similarity:** Rank document chunks according to query similarity.

---

## 🏗️ System Architecture

The application follows a retrieval-augmented generation pipeline.

```mermaid
flowchart TD
    A["Video Transcripts / JSON Data"] --> B["Text Chunking"]
    B --> C["BGE-M3 Embedding Generation"]
    C --> D["Batch Processing"]
    D --> E["Pandas DataFrame"]
    E --> F["Joblib Storage"]

    G["User Question"] --> H["Query Embedding"]
    H --> I["Cosine Similarity Search"]
    F --> I

    I --> J["Top 3 Relevant Chunks"]
    J --> K["Context + Prompt Generation"]
    K --> L["Llama 3.2 via Ollama"]
    L --> M["Context-Aware AI Answer"]
```

### How It Works

| Stage | Process |
|---|---|
| 01 | Load transcript data from JSON files |
| 02 | Split content into smaller text chunks |
| 03 | Generate embeddings using BGE-M3 |
| 04 | Store embeddings and metadata using Joblib |
| 05 | Convert incoming questions into embeddings |
| 06 | Calculate cosine similarity |
| 07 | Retrieve the top 3 relevant chunks |
| 08 | Generate a context-aware prompt |
| 09 | Generate the final answer using Llama 3.2 |

---

## 🛠️ Technology Stack

| Category | Technology | Usage |
|---|---|---|
| Language | Python | Application development |
| LLM Runtime | Ollama | Local model inference |
| Embedding Model | BGE-M3 | Vector embedding generation |
| Language Model | Llama 3.2 | Answer generation |
| Data Processing | Pandas | DataFrame operations |
| Numerical Computing | NumPy | Vector operations |
| Similarity Search | Scikit-learn | Cosine similarity |
| Persistence | Joblib | Saving and loading embeddings |
| Data Format | JSON | Transcript and chunk storage |
| API Integration | Requests | Ollama API communication |

---

## 📂 Project Structure

```text
RAG-Intelligence-Engine/
│
├── assets/
│   └── rag-banner.png
│
├── jsons/
│   └── transcript JSON files
│
├── videos/
│   └── source video files
│
├── create_chunks.py
├── reads_chunks.py
├── process_incoming.py
├── speech_to_text.py
│
├── prompt.txt
├── response.txt
│
├── embeddings_df.joblib
├── embeddings.pkl
├── output.json
│
├── .gitignore
└── README.md
```

### Core Files

| File | Responsibility |
|---|---|
| `create_chunks.py` | Processes source content into text chunks |
| `reads_chunks.py` | Generates embeddings and saves the DataFrame |
| `process_incoming.py` | Handles query embedding, retrieval and LLM inference |
| `speech_to_text.py` | Speech-to-text processing |
| `prompt.txt` | Prompt template |
| `response.txt` | Response output |
| `embeddings_df.joblib` | Persisted embedding DataFrame |
| `jsons/` | Transcript JSON files |
| `videos/` | Source video files |
| `assets/` | Project visual assets |

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL

cd RAG-Intelligence-Engine
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install requests numpy pandas scikit-learn joblib
```

### 4. Install Ollama

Download Ollama:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

### 5. Download Required Models

Embedding model:

```bash
ollama pull bge-m3
```

Generation model:

```bash
ollama pull llama3.2
```

Verify downloaded models:

```bash
ollama list
```

---

## 🚀 Running the Application

### Step 1: Generate Text Chunks

```bash
python create_chunks.py
```

Prepares transcript data and creates smaller text chunks.

### Step 2: Generate Embeddings

```bash
python reads_chunks.py
```

This process:

- Reads transcript JSON files.
- Generates BGE-M3 embeddings.
- Processes chunks in batches of 5.
- Creates a Pandas DataFrame.
- Saves the DataFrame using Joblib.

### Step 3: Run the Question Answering System

```bash
python process_incoming.py
```

Enter your question:

```text
Ask a Question: What is CSS Box Model?
```

### Step 4: Retrieve the Answer

The system:

1. Generates the query embedding.
2. Calculates cosine similarity.
3. Retrieves the top 3 relevant chunks.
4. Builds the context-aware prompt.
5. Sends the prompt to Llama 3.2.
6. Displays the generated answer.

---

## 📚 Using Your Own Data — Custom Knowledge Base

One of the main capabilities of this project is the ability to create a personalized knowledge base from your own video content.

You can use educational videos, tutorials, lectures, or other learning materials as your data source.

### Step 1 — Collect Your Videos

- Collect the video files you want to use as your knowledge source.
- Move all video files into the `videos/` folder.

### Step 2 — Convert Videos to MP3

- Convert all video files into MP3 audio files.
- Run the `video_to_mp3` script.
- Extract audio from each video for transcription.

### Step 3 — Convert MP3 Files to JSON

- Convert the generated MP3 files into JSON transcript files.
- Run the `mp3_to_json` script.
- Store the generated JSON files for further processing.

### Step 4 — Convert JSON Files into Vector Embeddings

- Use the `preprocess_json` script to process JSON files.
- Extract transcript text and divide it into smaller chunks.
- Generate vector embeddings using BGE-M3.
- Store embeddings and associated metadata in a Pandas DataFrame.
- Save the DataFrame as a Joblib pickle file.

### Step 5 — Prompt Generation and LLM Inference

- Load the saved Joblib file into memory.
- Accept a question from the user.
- Generate an embedding for the incoming question.
- Retrieve relevant chunks using cosine similarity.
- Construct a relevant prompt using the retrieved context.
- Feed the prompt to the LLM through Ollama.
- Generate a context-aware AI response.

### Custom Data Workflow

```mermaid
flowchart TD
    A["Your Video Files"] --> B["Video to MP3"]
    B --> C["MP3 to JSON Transcription"]
    C --> D["Text Chunking"]
    D --> E["BGE-M3 Embeddings"]
    E --> F["Pandas DataFrame"]
    F --> G["Joblib Pickle Storage"]

    H["User Question"] --> I["Query Embedding"]
    I --> J["Cosine Similarity"]
    G --> J
    J --> K["Relevant Context Retrieval"]
    K --> L["Prompt Generation"]
    L --> M["Ollama LLM"]
    M --> N["AI-Generated Answer"]
```

**Final Outcome:** Your own video content becomes a searchable knowledge base that you can interact with through natural-language questions.

---

## 🔍 Semantic Retrieval & Similarity Search

The project uses cosine similarity to identify the most relevant text chunks for an incoming query.

### Cosine Similarity Formula

\[
\operatorname{Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Where:

- **A:** User query embedding.
- **B:** Document chunk embedding.
- **A · B:** Dot product of both vectors.
- **||A|| and ||B||:** Vector magnitudes.

A higher cosine similarity score indicates greater directional similarity between the query and document embeddings.

The system ranks the retrieved chunks and selects the top 3 results for context generation.

---

## ⚡ Performance & Storage

### Batch Embedding Processing

- Batch size: 5 text chunks.
- Processes multiple text chunks in smaller batches.
- Helps manage embedding API requests.
- Displays embedding progress during processing.

### Joblib Persistence

- Saves the generated embedding DataFrame.
- Loads previously generated embeddings.
- Avoids unnecessary embedding regeneration on subsequent runs.
- Keeps document metadata associated with the vectors.

---

## 📸 Application Workflow

The following stages represent the main application experience:

| Stage | Expected Output |
|---|---|
| Embedding Generation | Progress of processed text chunks |
| Data Persistence | Saved embedding DataFrame |
| Query Input | User enters a natural-language question |
| Retrieval | Top 3 matching text chunks |
| LLM Inference | Context-aware answer |
| Final Output | Generated AI response |

---

## 🔮 Future Improvements

- [ ] FAISS vector database integration.
- [ ] Streamlit-based interactive user interface.
- [ ] PDF and DOCX document support.
- [ ] Multi-document knowledge retrieval.
- [ ] Conversation memory.
- [ ] Source citations and document references.
- [ ] Advanced retrieval and reranking.
- [ ] Retrieval performance optimization.
- [ ] Document upload functionality.
- [ ] Evaluation of retrieval accuracy and answer quality.

---

## 🎓 Key Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Text Embeddings
- Semantic Search
- Vector Similarity
- Cosine Similarity
- Prompt Engineering
- Local LLM Deployment
- REST API Integration
- Data Processing with Pandas
- Embedding Persistence using Joblib
- Custom Knowledge Base Development

---

## 👨‍💻 Author

**RAG Intelligence Engine**

Developed as a hands-on Generative AI and AI Engineering project.

**Areas of Interest:**

Data Science · Machine Learning · Generative AI · AI Engineering · NLP

---

<div align="center">

### ⚡ RAG INTELLIGENCE ENGINE

**Your Data. Your Knowledge. Intelligent Answers.**

Built with Python | Ollama | BGE-M3 | Llama 3.2

</div>
