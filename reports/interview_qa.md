# AI Business Intelligence Assistant - Technical Interview Guide

Structured responses for 15 core AI Engineering, RAG, and LLM System interview topics.

---

## 1. What is Retrieval-Augmented Generation (RAG)?
**Answer**:
"**RAG (Retrieval-Augmented Generation)** is an AI architectural pattern that combines parametric knowledge (pre-trained LLM weights) with non-parametric external knowledge (corporate vector databases).
When a user asks a question, the RAG pipeline retrieves relevant document chunks from a vector database using semantic similarity search, passes these chunks as context into the LLM prompt, and generates a grounded response—eliminating hallucinations and enabling real-time corporate knowledge access."

---

## 2. How does Vector Search and Text Embeddings work?
**Answer**:
"- **Text Embeddings**: Neural network models (e.g. `text-embedding-ada-002`) map text strings into high-dimensional dense vector spaces (e.g., 1,536 dimensions) where semantically similar texts reside close together.
- **Vector Search**: Computes similarity metrics (Cosine Distance or Dot Product) between the query embedding vector and stored document chunk vectors to retrieve top-*K* nearest neighbors."

---

## 3. How do you implement Natural Language to SQL (NL2SQL) translation?
**Answer**:
"1. **Schema Context Injection**: The LLM prompt is injected with database table DDL definitions, column names, data types, and value sample ranges.
2. **Few-Shot Prompting**: Include 3–5 representative pairs of natural language prompts and ideal SQL queries (e.g. Month-to-date sales, Loss leader analysis).
3. **Execution & Validation**: The generated SQL query is passed through a read-only security validator before executing against the database engine."

---

## 4. How do you prevent SQL Injection and unauthorized data access in AI systems?
**Answer**:
"1. **Strict Read-Only Enforcement**: Enforce AST (Abstract Syntax Tree) or regex rules verifying queries begin strictly with `SELECT` or `WITH`.
2. **Blocked DDL/DML Keywords**: System level rejection of `DROP`, `ALTER`, `DELETE`, `UPDATE`, `INSERT`, `EXEC`, and semicolon chaining.
3. **Database Role Privileges**: Execute queries using a restricted read-only database user account."

---

## 5. How do you mitigate LLM Hallucinations in BI Reporting?
**Answer**:
"In Business Intelligence, hallucinations in financial metrics are unacceptable. I mitigate hallucinations by **separating calculation from generation**:
- Calculations are executed by deterministic database engines (SQLite/Postgres SQL queries).
- The LLM is only responsible for query translation and narrative synthesis of actual returned SQL data rows."

---

## 6. What is the difference between Fine-Tuning an LLM and RAG?
**Answer**:
"- **Fine-Tuning**: Modifies model weights by training on specialized domain data. Ideal for changing response style, tone, or specific syntax rules. Expensive to update.
- **RAG**: Injects external knowledge dynamically at query time without modifying model weights. Ideal for rapidly changing enterprise datasets (inventory, daily sales) and document search."

---

## 7. How do you handle schema changes (Database Drift) in NL2SQL systems?
**Answer**:
"I built a dynamic schema extraction module in `nl2sql_engine.py` that queries SQLAlchemy database metadata (`inspector.get_columns()`) at runtime. When columns or tables change, the schema context injected into the system prompt updates automatically."

---

## 8. What are Vector Databases (FAISS, ChromaDB, Pinecone)?
**Answer**:
"Vector databases are specialized storage engines optimized for indexing and querying high-dimensional vector embeddings using Approximate Nearest Neighbor (ANN) indexing algorithms like HNSW (Hierarchical Navigable Small World) or IVF-PQ."

---

## 9. How do you evaluate NL2SQL accuracy in production?
**Answer**:
"1. **Execution Accuracy**: Percentage of generated SQL queries that execute without syntax errors.
2. **Result Set Exact Match**: Comparing output data rows of generated SQL against human-annotated ground-truth SQL queries across a test benchmark dataset."

---

## 10. How do you select the appropriate chart type automatically?
**Answer**:
"Based on SQL query result structure:
- **Timeline Data** (`order_date`, `month`): Line Chart.
- **Categorical Comparisons** (`category`, `region`): Bar Chart or Doughnut Chart.
- **Single Metric / Ratio**: KPI Stat Card."

---

## 11. What is Prompt Engineering and how was it used?
**Answer**:
"Prompt engineering involves structuring system instructions, constraints, context, and output schemas to guide LLMs. I used System Prompts with strict JSON output schemas to enforce structured JSON responses containing `sql_query`, `chart_type`, and `title`."

---

## 12. How does FastAPI handle asynchronous AI request processing?
**Answer**:
"FastAPI uses Python `async/await` syntax powered by Starlette and Uvicorn. Non-blocking database calls and HTTP LLM API requests run asynchronously on an event loop, allowing thousands of concurrent client connections."

---

## 13. What is Role-Based Access Control (RBAC) in enterprise BI?
**Answer**:
"RBAC restricts data visibility based on user roles (e.g., Regional Manager can only query `region = 'West'`). In NL2SQL systems, we append mandatory `WHERE` clause filters (`WHERE region = currentUser.region`) to all generated queries."

---

## 14. What are the limitations of current LLM-based BI systems?
**Answer**:
"1. Ambiguous user questions ('How are sales doing?') require clarification loops.
2. Complex multi-table JOINs across 10+ tables can exceed context window token limits."

---

## 15. What future enhancements would you implement?
**Answer**:
"1. **Multi-Agent Orchestration (LangGraph / AutoGen)**: Separate agents for SQL Generation, Data Validation, Chart Formatting, and Executive Strategy.
2. **MCP (Model Context Protocol) Integration**: Standardize database and vector tool connections across local and cloud environments."
