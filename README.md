# Python Assignment: API, Data Visualization, CSV Import and Personal Projects

Three small Python scripts that work with REST APIs, SQLite and matplotlib, plus links to two personal projects.

## Problems

### 1. API Data Retrieval and Storage
Fetches a list of books (title, author, publication year) from the Open Library REST API, stores them in a local SQLite database (`books.db`) and prints the stored rows.

- Script: `books_api.py`
- API: `https://openlibrary.org/search.json?q=computer+programming&limit=20`
- Handles API errors and database errors with try/except.

### 2. Data Processing and Visualization
Fetches student test scores (name, score) from an API, calculates the average and draws a bar chart with a dashed line at the average.

- Script: `student_scores.py`
- Data source: a JSON file hosted on GitHub Gist, read through its raw URL.
- Prints the number of students and the average score, then shows the chart.

### 3. CSV Data Import to a Database
Reads user information (name, email) from `users.csv` and inserts it into a SQLite database (`users.db`).

- Script: `csv_to_db.py`
- Input: `users.csv` with the columns `name,email`
- The `email` column is `UNIQUE` and the insert uses `INSERT OR IGNORE`, so running the script again does not create duplicate rows.

### 4. Most complex Python code: TripWeaver AI
A multi-agent travel orchestration system built with LangGraph and MCP. It includes guardrails and a human-in-the-loop approval step.

Link: https://github.com/preetham789/TripWeaver-AI-Multi-Agent-Travel-Orchestration

### 5. Most complex database code: Finance RAG System
An end-to-end retrieval system over 50 banking PDFs (9,155 pages, 33,229 chunks). Chunks are embedded with BAAI/bge-small-en-v1.5 and stored in ChromaDB (HNSW index). Retrieval combines dense search with BM25, and answers go through a verification layer with page citations. The API runs on FastAPI with a Streamlit front end.

It was tested on a 63-question labeled dataset and scored 0.822 retrieval relevance (RAGAS) with no hallucinations.

Link: https://github.com/preetham789/finance-rag

## Requirements

- Python 3
- Libraries: `requests`, `matplotlib`

```bash
pip install requests matplotlib
```

`sqlite3` and `csv` come with Python.

## How to run

```bash
python books_api.py
python student_scores.py
python csv_to_db.py
```

Keep `users.csv` in the same folder as `csv_to_db.py`. Problems 1 and 2 need an internet connection.

## Notes

- `books_api.py` adds new rows on every run. Delete `books.db` for a clean table.

# Assignment 2 and 3

## Assignment 2

### 1. Self-rating

| Area | Rating |
|------|--------|
| LLM | A |
| Deep Learning | B |
| AI | A |
| ML | B |

A = can code independently, B = can code under supervision, C = little or no understanding.

### 2. Key components of an LLM chatbot

- **Interface:** a web or chat UI that sends messages to a backend API (FastAPI).
- **Orchestration:** LangChain or LangGraph builds the prompt, calls the model and tools, and handles errors.
- **LLM:** a hosted model (GPT, Claude, LLaMA on Groq) or a self-hosted one.
- **Retrieval (RAG):** documents are chunked, embedded and stored in a vector database. The closest chunks are added to the prompt so answers come from real content.
- **Memory:** recent chat history in the prompt, plus a database for long-term context.
- **Guardrails:** checks for unsafe content, prompt injection and unsupported answers.
- **Evaluation:** logging, latency tracking and tests on a labeled question set.

Flow: user message, guardrails, retrieval, prompt, LLM, answer check, reply.

### 3. Vector databases

A vector database stores embeddings, which are lists of numbers that capture the meaning of text or images. A search returns the items closest to the query vector, so it matches meaning instead of exact keywords. Approximate nearest neighbor indexes like HNSW keep it fast on millions of vectors. Most also support metadata filters and hybrid (vector plus keyword) search.

**Problem:** a bank chatbot over about 5 million policy chunks. Each department sees only its own documents, and data must stay on the bank's servers.

**Choice: Qdrant, self-hosted.**
- Metadata filtering handles department-level access.
- Hybrid search helps with exact terms like policy codes.
- Runs in Docker or Kubernetes, so data stays on-premise.

ChromaDB suits prototypes, pgvector suits small PostgreSQL setups, and Pinecone is cloud-only, so I ruled them out here.

## Assignment 3

**Project:** Finance RAG System
**Link:** https://github.com/preetham789/finance-rag

**Why it's hard:**
1. Banking PDFs mix tables and varied layouts, so turning 9,155 pages into 33,229 useful chunks took a lot of tuning.
2. Vector search missed exact terms, so I built hybrid retrieval (dense plus BM25) and reached 0.822 retrieval relevance.
3. Wrong answers are costly in finance, so I added answer verification, page citations and a 63-question test set, and measured 0% hallucination.
