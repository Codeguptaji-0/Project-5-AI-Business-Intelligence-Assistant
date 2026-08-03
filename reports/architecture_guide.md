# AI Business Intelligence Assistant - System Architecture & RAG Guide

## 1. System Architecture Overview

The AI Business Intelligence Assistant is designed as a hybrid **NL2SQL + RAG (Retrieval-Augmented Generation)** architecture enabling non-technical enterprise leaders to query business databases and unstructured PDF/CSV documents in plain English.

```
                                  +---------------------------------------+
                                  |            USER PROMPT                |
                                  | "Show total sales by category"        |
                                  +-------------------+-------------------+
                                                      |
                                                      v
                                  +-------------------+-------------------+
                                  |           FASTAPI GATEWAY             |
                                  +---------+-------------------+---------+
                                            |                   |
                     +----------------------+                   +----------------------+
                     |                                                                 |
                     v                                                                 v
+--------------------+-------------------+                           +-----------------+-------------------+
|      NATURAL LANGUAGE TO SQL (NL2SQL)  |                           |     RETRIEVAL-AUGMENTED GENERATION    |
|  • Inspects Database Table Schema      |                           |  • Vector Embedding Similarity    |
|  • Translates Intent to SELECT Query   |                           |  • Retrieves Policy & Strategy    |
|  • Read-Only SQL Security Sandbox      |                           |    Knowledge Chunks               |
+--------------------+-------------------+                           +-----------------+-------------------+
                     |                                                                 |
                     v                                                                 v
+--------------------+-------------------+                           +-----------------+-------------------+
|     SQL DATABASE EXECUTION ENGINE      |                           |     EXECUTIVE INSIGHT RECOMMENDER   |
|  • Executes SQL on SQLite / Postgres   |                           |  • Formulates C-Suite Recommendations|
|  • Formats Tabular Results             |                           |  • Selects Optimal Chart.js Visual|
+--------------------+-------------------+                           +-----------------+-------------------+
                     |                                                                 |
                     +----------------------+                   +----------------------+
                                            |                   |
                                            v                   v
                                  +---------+-------------------+---------+
                                  |       INTERACTIVE AI COPILOT UI       |
                                  |  • Conversational Stream  • Chart Canvas |
                                  +---------------------------------------+
```

---

## 2. Natural Language to SQL (NL2SQL) & Security Protocols

### Security Sandbox Rules:
1. **Read-Only Enforcement**: Every generated query must pass string verification ensuring it begins strictly with `SELECT` or `WITH`.
2. **Blocked Keywords**: Queries containing `DROP`, `DELETE`, `UPDATE`, `ALTER`, `INSERT`, `TRUNCATE`, or `; --` are rejected automatically.
3. **Parameter Parameterization**: Numerical inputs are bounds-tested to prevent SQL injection vulnerabilities.

---

## 3. RAG Pipeline & Hallucination Mitigation

1. **Chunking & Vector Indexing**: Uploaded corporate documents (policy PDFs, strategy markdown) are split into 500-token chunks and indexed in `data/vector_db/document_index.json`.
2. **Grounding in Database Truth**: Rather than allowing LLMs to guess business metrics (hallucination), the assistant grounds every statement in actual SQL query execution outputs from the database.
3. **RAG Context Verification**: Business recommendations cross-reference retrieved policy chunks (e.g. discount policy rules) before presenting action items to the user.
