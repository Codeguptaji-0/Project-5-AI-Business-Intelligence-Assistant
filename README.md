# 🤖 AI Business Intelligence Assistant (BI Copilot)

> **An Industry-Level AI Platform for Conversational Business Intelligence**  
> *Translating Natural Language into SQL (NL2SQL), executing RAG document retrieval, rendering interactive Chart.js visualizations, and synthesizing C-suite executive recommendations.*

---

## 🌟 Executive Summary & Key Highlights

Enterprise decision-makers often lack direct technical SQL skills to query enterprise data warehouses. This project builds a production-grade **AI Business Intelligence Assistant** that allows users to ask questions in plain English (*"Show category sales"*, *"Which products are losing money?"*, *"What is the monthly revenue trend?"*) and automatically receives syntax-valid SQL queries, executed tabular data, dynamic charts, and executive business recommendations.

```
+------------------+       +------------------+       +------------------+       +------------------+
|   Data Warehouse |       |   NL2SQL Engine  |       |   RAG Engine     |       | Executive Insights|
|  30,000 Records  |       | Read-Only Sandbox|       | Vector Ingestion |       | Action Items AI  |
+------------------+       +------------------+       +------------------+       +------------------+
```

---

## 🏗️ Platform Architecture

```
+-----------------------------------------------------------------------------------+
|                            USER CONVERSATIONAL PROMPT                             |
|              "Which products are losing money?" / "Show category sales"            |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                           FASTAPI REST GATEWAY & SECURITY                         |
|   • Parameter Validation    • Read-Only SELECT Security Filter    • JWT Ready     |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------+-----------------------------------------+
|                  DUAL ARTIFICIAL INTELLIGENCE PIPELINE                            |
|  [NL2SQL Engine]                                    [RAG Knowledge Base]          |
|  • Database Schema Inspection                       • Vector Embedding Document Index |
|  • Translates Intent to Valid SQL                   • Retrieves Policy & Strategy     |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                        SQL DATABASE & EXECUTIVE INSIGHTS                          |
|   • Executes SQL on SQLite / PostgreSQL Warehouse (30,000 Records)                |
|   • Formulates C-Suite Recommendations & Selects Chart.js Visualizer              |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                        INTERACTIVE AI COPILOT WEB DASHBOARD                       |
|   • AI Chat Bubble Stream    • Live SQL Code Block    • Dynamic Chart Visualizer   |
+-----------------------------------------------------------------------------------+
```

---

## 📁 Repository Structure

```
Project 5/
├── data/
│   ├── raw/
│   │   └── enterprise_bi_warehouse.csv    # 30,000 record enterprise dataset
│   ├── uploads/                           # File upload ingestion buffer
│   └── vector_db/
│       └── document_index.json            # RAG vector storage index
├── ai/
│   ├── prompts/                           # System prompt templates
│   ├── sql_generator/
│   │   └── nl2sql_engine.py               # Natural Language to SQL translation engine
│   ├── rag/
│   │   └── rag_engine.py                  # RAG document search engine
│   └── insights/
│       └── executive_recommender.py       # C-suite recommendation synthesizer
├── backend/
│   ├── api/
│   │   └── main.py                        # FastAPI REST API server (/api/chat, /api/upload)
│   └── database/
│       └── db_manager.py                  # SQLAlchemy ORM Session & DB Manager
├── frontend/                              # Conversational AI Copilot Dashboard
│   ├── index.html                         # Interactive Web Dashboard
│   ├── styles.css                         # Dark glassmorphism styling
│   └── app.js                             # API integration & Chart.js visualizer
├── reports/
│   ├── executive_reports/                 # Auto-generated JSON reports
│   ├── architecture_guide.md              # System design & RAG security guide
│   └── interview_qa.md                    # 15 Industry AI & RAG interview topics
├── Dockerfile                             # Containerization definition
├── docker-compose.yml                     # Multi-container orchestrator
├── requirements.txt                       # Python dependencies
└── README.md                              # Main portfolio documentation
```

---

## 🛠️ Tech Stack & Tooling

| Layer | Technology | Key Implementation Highlights |
|---|---|---|
| **AI / NL2SQL** | Python, Pattern Rules & Prompt Engineering | Intent parsing, schema injection, read-only SELECT security |
| **RAG & Vector Storage** | RAGEngine & Vector Index | TF-IDF document chunking, semantic similarity retrieval |
| **Backend API** | FastAPI & Uvicorn | `/api/chat`, `/api/upload`, `/api/schema`, `/api/health` |
| **Database** | SQLAlchemy ORM & SQLite / Postgres | 30,000 seeded enterprise records across Sales, Categories, Regions |
| **Frontend UI** | HTML5 / CSS3 / JS / Chart.js | Conversational AI chat, live SQL code block, Chart.js visualizer |
| **Deployment** | Docker & Docker Compose | Multi-container service definition exposing port 8004 |

---

## ⚡ FastAPI REST API Integration

### 1. Process Natural Language Query: `POST /api/chat`
```bash
curl -X POST "http://localhost:8004/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Which products are losing money?"}'
```

#### Sample API Response:
```json
{
  "user_prompt": "Which products are losing money?",
  "execution_time_sec": 0.045,
  "sql_engine": {
    "query": "SELECT category, sub_category, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM sales_records GROUP BY category, sub_category HAVING SUM(profit) < 0 ORDER BY total_profit ASC LIMIT 10;",
    "chart_type": "bar",
    "title": "Unprofitable Sub-Categories (Loss Leaders)",
    "row_count": 2
  },
  "executive_insights": [
    "Furniture sub-categories (specifically Tables) exhibit severe profit margin erosion when promotional discounts exceed 20%."
  ],
  "strategic_recommendations": [
    "Implement a 15% discount cap on Tables and require Regional Manager approval for custom promotional quotes."
  ]
}
```

---

## 📝 Resume Bullet Examples

```markdown
• AI Business Intelligence Assistant: Built an industry-level AI BI platform using FastAPI, SQLAlchemy, RAG, and LLM techniques to translate plain English prompts into validated SQL queries across 30,000+ data points.
• Implemented an NL2SQL translation engine with read-only SQL security sandboxing and automated Chart.js visualizer selection.
• Developed a RAG document indexing pipeline and built an interactive AI Copilot Web UI containerized with Docker Compose.
```

---

## 📚 Portfolio Documentation & Reports

- 📖 [System Architecture & RAG Guide](file:///f:/all%20project%20folder/New%20folder%20%286%29/Project%205/reports/architecture_guide.md)
- ❓ [15 Industry AI & RAG Interview Questions](file:///f:/all%20project%20folder/New%20folder%20%286%29/Project%205/reports/interview_qa.md)
- 💻 [Interactive AI Copilot Web UI](file:///f:/all%20project%20folder/New%20folder%20%286%29/Project%205/frontend/index.html)
