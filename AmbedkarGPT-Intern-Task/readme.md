# 🙏 AmbedkarGPT - RAG-based Q&A System

A command-line Q&A system powered by Retrieval-Augmented Generation (RAG) that answers questions based on Dr. B.R. Ambedkar's "Annihilation of Caste" speech excerpt.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1.0-green)](https://langchain.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📖 Table of Contents
- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Troubleshooting](#-troubleshooting)
- [Examples](#-examples)
- [Contributing](#-contributing)

---

## 🎯 Overview

This project demonstrates a complete RAG (Retrieval-Augmented Generation) pipeline that:
1. Loads text from Dr. B.R. Ambedkar's speech
2. Splits it into semantic chunks
3. Creates vector embeddings
4. Stores them in a local vector database
5. Retrieves relevant context for user queries
6. Generates accurate answers using a local LLM

**No API keys required. Everything runs 100% locally on your machine.**

---

## ✨ Features

- ✅ **Fully Local** - No cloud APIs, no internet required after setup
- ✅ **Zero Cost** - Uses free, open-source models
- ✅ **Interactive CLI** - Ask unlimited questions in real-time
- ✅ **Source Citation** - Shows which text chunks were used
- ✅ **Easy Setup** - Step-by-step installation guide
- ✅ **Cross-Platform** - Works on Windows, Mac, and Linux

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| **Framework** | LangChain 0.1.0 |
| **Vector DB** | FAISS (Facebook AI Similarity Search) |
| **Embeddings** | HuggingFace `sentence-transformers/all-MiniLM-L6-v2` |
| **LLM** | Ollama with Mistral 7B |
| **Language** | Python 3.8+ |

---

## 📋 Prerequisites

Before starting, ensure you have:

- **Python 3.8 or higher** ([Download here](https://www.python.org/downloads/))
- **4GB+ RAM** (8GB recommended)
- **5GB free disk space** (for models)
- **Git** ([Download here](https://git-scm.com/downloads))

---

## 🚀 Installation

### Step 1: Install Ollama

Ollama is required to run the Mistral LLM locally.

#### **Windows:**
1. Download Ollama from: https://ollama.ai/download
2. Run the installer
3. Open Command Prompt or PowerShell and verify:
```bash
ollama --version
```

#### **Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

#### **Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Download Mistral Model

This downloads the 4GB Mistral 7B model (one-time download):

```bash
ollama pull mistral
```

**Verify it works:**
```bash
ollama run mistral "Hello, how are you?"
```
Type `/bye` to exit.

---

### Step 3: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AmbedkarGPT-Intern-Task.git
cd AmbedkarGPT-Intern-Task
```

**Or download as ZIP** and extract it.

---

### Step 4: Set Up Python Virtual Environment

#### **Windows (PowerShell/CMD):**
```bash
# Create virtual environment
python -m venv venv

# Activate it
# PowerShell:
.\venv\Scripts\Activate.ps1
# CMD:
venv\Scripts\activate.bat
```

#### **Mac/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate
```

**You should see `(venv)` appear in your terminal!**

---

### Step 5: Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install required packages (takes 5-10 minutes)
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed langchain-0.1.0 langchain-community-0.0.10 faiss-cpu ...
```

---

## ▶️ Usage

### Run the System

With your virtual environment activated:

```bash
python main.py
```

### What Happens:

1. **Demo Mode** - Automatically answers 3 example questions
2. **Interactive Mode** - You can ask your own questions

### Example Session:

```
================================================================================
🙏 Welcome to AmbedkarGPT - RAG-based Q&A System
================================================================================

🔄 Loading speech document...
✅ Loaded document with 752 characters
🔄 Splitting text into chunks...
✅ Created 5 text chunks
🔄 Loading embedding model (this may take a moment)...
✅ Embedding model loaded
🔄 Creating vector store...
✅ Vector store created and saved
🔄 Connecting to Ollama (Mistral 7B)...
✅ LLM initialized
🔄 Setting up QA chain...
✅ QA chain ready!

📋 Running example questions:

❓ Question: What is the real remedy according to the text?
🔄 Retrieving relevant context and generating answer...

💡 Answer: The real remedy is to destroy the belief in the sanctity of the shastras.

📚 Source Context Used:
[Chunk 1]
The real remedy is to destroy the belief in the sanctity of the shastras...

================================================================================

💬 Interactive Mode - Ask your own questions!
Type 'quit' or 'exit' to stop.

Your question: What is the main enemy?
❓ Question: What is the main enemy?
🔄 Retrieving relevant context and generating answer...

💡 Answer: According to the text, the real enemy is the belief in the shastras.

Your question: quit

👋 Thank you for using AmbedkarGPT!
```

---

## 📁 Project Structure

```
AmbedkarGPT-Intern-Task/
│
├── main.py                 # Main application code
├── requirements.txt        # Python dependencies
├── speech.txt             # Source text (Dr. Ambedkar's speech)
├── README.md              # This file
├── .gitignore             # Git ignore rules
│
├── venv/                  # Virtual environment (not in git)
└── faiss_index/           # Vector database (created on first run, not in git)
```

---

## 🧠 How It Works

### Architecture Overview

```
┌─────────────────┐
│   speech.txt    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Text Splitter  │  Split into chunks (200 chars each)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Embeddings    │  Convert to vectors (384 dimensions)
│  (HuggingFace)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FAISS Vector   │  Store vectors locally
│    Database     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  User Question  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Retriever     │  Find top 3 relevant chunks
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Mistral 7B LLM  │  Generate answer from context
│    (Ollama)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     Answer      │
└─────────────────┘
```

### Technical Details

- **Chunk Size:** 200 characters with 50-character overlap
- **Embedding Model:** `all-MiniLM-L6-v2` (384 dimensions)
- **Vector Store:** FAISS with L2 distance metric
- **Retrieval:** Top-k similarity search (k=3)
- **LLM Temperature:** 0.3 (focused, deterministic responses)
- **Chain Type:** "stuff" (concatenates all retrieved documents)

---

## 🔧 Troubleshooting

### ❌ "Ollama not found" or "Connection refused"

**Solution:**
```bash
# Make sure Ollama is running
ollama serve

# In another terminal, test it
ollama run mistral "test"
```

---

### ❌ "ModuleNotFoundError: No module named 'langchain'"

**Solution:**
```bash
# Make sure virtual environment is activated
# You should see (venv) in your prompt

# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Mac/Linux:
source venv/bin/activate

# Then reinstall
pip install -r requirements.txt
```

---

### ❌ "Microsoft Visual C++ 14.0 or greater is required"

**Solution:** You're using an old version of the code. Make sure your `requirements.txt` uses `faiss-cpu` instead of `chromadb`.

```txt
langchain==0.1.0
langchain-community==0.0.10
faiss-cpu
sentence-transformers
huggingface-hub
torch
transformers
```

---

### ❌ First run is very slow (10+ minutes)

**Normal!** The first run downloads:
- Embedding model (~80MB)
- May download PyTorch (~2GB) if not cached

Subsequent runs are much faster (5-10 seconds).

---

### ❌ "FAISS index not found" on subsequent runs

**Solution:** The vector store is rebuilt each time. This is intentional for this demo. To load existing index:

```python
# In main.py, replace the creation code with:
vectorstore = FAISS.load_local("./faiss_index", embeddings)
```

---

### ❌ Answers are not relevant or hallucinating

**Solution:**
- The text is very short, so some questions may not have answers
- Try questions directly related to the speech content
- Reduce temperature in `main.py` (line 59): `temperature=0.1`

---

## 💡 Examples

### Good Questions (Based on Speech Content):

✅ "What is the real remedy?"  
✅ "What must people stop believing in?"  
✅ "How does the author describe social reform?"  
✅ "What is the real enemy?"  
✅ "Can you practice caste and believe in shastras?"

### Questions With No Answer:

❌ "What is Dr. Ambedkar's birth date?" (Not in text)  
❌ "Tell me about the Constitution of India" (Not in text)

---

## 🎓 Learning Resources

Want to understand RAG better?

- **LangChain Docs:** https://python.langchain.com/docs/get_started/introduction
- **FAISS Tutorial:** https://github.com/facebookresearch/faiss/wiki
- **Ollama Guide:** https://github.com/ollama/ollama/blob/main/README.md
- **RAG Explanation:** https://www.pinecone.io/learn/retrieval-augmented-generation/

---

## 🤝 Contributing

This is an assignment project, but suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

---

## 📄 License

This project is created for educational purposes as part of the Kalpit Pvt Ltd AI Intern Assignment.

---

## 👤 Author

**Your Name**
- GitHub: [@LakshyaVerma123kl](https://github.com/LakshyaVerma123kl)
- Email: Lakshya123kl@gmail.com

---

## 🙏 Acknowledgments

- **Dr. B.R. Ambedkar** - For the powerful speech excerpt
- **Kalpit Pvt Ltd** - For the assignment opportunity
- **Anthropic, Meta, HuggingFace** - For open-source AI tools

---



**Made with ❤️ for the Kalpit Pvt Ltd AI Intern Assignment**

⭐ **Star this repo if you found it helpful!**
