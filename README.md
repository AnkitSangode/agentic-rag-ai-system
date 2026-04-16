# 🚀 Agentic RAG AI System (LangGraph + FastAPI + React)

An industry-grade **Agentic Retrieval-Augmented Generation (RAG)** system built with **LangGraph**, **FastAPI**, and **React**, featuring intelligent reasoning, hybrid retrieval, streaming responses, and long-term memory.

---

## 🧠 Overview

This project implements an **AI agent system** that can:

* Understand user queries
* Decide when to retrieve knowledge
* Perform hybrid search (semantic + keyword)
* Generate contextual answers
* Maintain conversation memory
* Stream responses in real-time

It mimics how modern AI systems like **ChatGPT + Perplexity** operate under the hood.

---

## 🎥 Demo

> 📌 *Coming soon...*

[🔗 Demo Video Link](#)

---

## 🖼️ Screenshots

### 💬 Chat Interface
![Chat UI](./assets/chat-ui.png)

### ⚡ Real-time Streaming Response
![Streaming](./assets/streaming.png)

### 📄 Source Attribution (RAG)
![Sources](./assets/sources.png)

### 🧠 Multi-turn Conversation (Memory)
![Memory](./assets/memory.png)

### 📤 Document Upload
![Upload](./assets/upload_flow.png)

### ⚙️ Agent Execution Logs
![Logs](./assets/backend.png)



---

## 🏗️ Architecture

### 🏗️ System Architecture
![Architecture](./assets/architecture_workflow.png)

---

## ⚙️ Tech Stack

### 🧠 AI / Backend

* LangGraph (Agent workflow)
* FastAPI (Backend API)
* OpenAI (LLM + Embeddings)
* ChromaDB (Vector database)
* BM25 (Keyword retrieval)

### 🌐 Frontend

* React
* Tailwind CSS

---

## 🔥 Features

### 🤖 Agentic Workflow

* Reason → Act → Observe → Generate loop
* Dynamic tool selection

### 🔍 Hybrid Retrieval

* Semantic Search (Embeddings)
* Keyword Search (BM25)
* Deduplication + Reranking

### 🧠 Memory System

* Conversation history storage
* Context-aware responses

### ⚡ Streaming Responses

* Real-time token streaming from LLM

### 📄 Multi-PDF Support

* Upload and query multiple documents

### 🧾 Source Attribution

* Displays document chunks used for answers

---

## 🧩 System Flow

```
User Query
   ↓
Reason Node (decide tool)
   ↓
Act Node (execute tool)
   ↓
Observe Node (evaluate)
   ↓
Generate Node (final answer)
   ↓
Streaming Response
```

---

## 📁 Project Structure

```
ai-agent-system/
│
├── app/
│   ├── api/               # FastAPI routes
│   ├── graph/             # LangGraph nodes + edges
│   ├── services/
│   │   ├── ingestion/     # PDF processing
│   │   ├── retrieval/     # RAG + hybrid search
│   │   ├── embedding/
│   │   └── llm/
│   ├── memory/            # Chat memory
│   └── tools/             # Tool registry
│
├── frontend/              # React UI
├── assets/                # Images (screenshots, diagrams)
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/AnkitSangode/agentic-rag-system.git
cd agentic-rag-system
```

---

### 2️⃣ Backend Setup

```bash
cd ai-agent-system
python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

---

### 3️⃣ Environment Variables

Create `.env` file:

```env
OPENAI_API_KEY=your_api_key
```

---

### 4️⃣ Run Backend

```bash
uvicorn app.main:app --reload
```

---

### 5️⃣ Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## 🧪 Example Queries

* “Summarize the uploaded document”
* “What are convolutional layers?”
* “Explain the invoice details”

---

## 📊 Future Improvements

* LangGraph advanced state management
* Multi-agent orchestration
* Tool-based UI rendering
* Evaluation metrics (hallucination detection

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* OpenAI
* LangGraph
* ChromaDB

---

## 📬 Contact


* LinkedIn: [https://www.linkedin.com/in/ankit-sangode-n/](#)
* GitHub: [https://github.com/AnkitSangode](#)

---

⭐ If you found this project helpful, consider giving it a star!
