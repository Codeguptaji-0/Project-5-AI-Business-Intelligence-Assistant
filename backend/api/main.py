import os
import sys
import json
import time
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Optional, List

# Add paths to sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.join(BASE_DIR, "ai", "sql_generator"))
sys.path.append(os.path.join(BASE_DIR, "ai", "rag"))
sys.path.append(os.path.join(BASE_DIR, "ai", "insights"))
sys.path.append(os.path.join(BASE_DIR, "backend", "database"))

from nl2sql_engine import nl2sql_engine
from rag_engine import rag_engine
from executive_recommender import recommender
from db_manager import get_db_session, SalesRecord

app = FastAPI(
    title="AI Business Intelligence Assistant API",
    description="Enterprise AI Copilot backend delivering Natural Language to SQL (NL2SQL), RAG Document Search, Dynamic Chart Configs, and Executive Business Insights.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str = Field("Show total sales by category", example="Show total sales by category")

@app.get("/api/health")
def health_check():
    session = get_db_session()
    try:
        count = session.query(SalesRecord).count()
        return {
            "status": "online",
            "database_connected": True,
            "total_records_in_warehouse": count,
            "rag_documents_indexed": len(rag_engine.documents)
        }
    finally:
        session.close()

@app.post("/api/chat")
def process_bi_query(req: ChatRequest):
    prompt = req.prompt.strip()
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt cannot be empty.")

    t0 = time.time()

    # 1. Natural Language to SQL Execution
    sql_result = nl2sql_engine.generate_sql(prompt)

    # 2. RAG Context Document Search
    rag_chunks = rag_engine.search_similar_chunks(prompt, top_k=2)

    # 3. Synthesize Executive Insights & Recommendations
    insights_res = recommender.synthesize_insights(prompt, sql_result, rag_chunks)

    duration = round(time.time() - t0, 3)

    return {
        "user_prompt": prompt,
        "execution_time_sec": duration,
        "sql_engine": {
            "query": sql_result.get("sql_query"),
            "chart_type": sql_result.get("chart_type", "bar"),
            "title": sql_result.get("title", "Analysis Result"),
            "columns": sql_result.get("columns", []),
            "rows": sql_result.get("rows", []),
            "row_count": sql_result.get("row_count", 0)
        },
        "rag_context": [
            {"title": c["title"], "snippet": c["content"][:120] + "..."} for c in rag_chunks
        ],
        "executive_insights": insights_res["key_insights"],
        "strategic_recommendations": insights_res["strategic_recommendations"],
        "ai_response_markdown": f"### {sql_result.get('title', 'BI Analysis')}\n" +
                                f"I executed the generated SQL query against the enterprise warehouse (**{sql_result.get('row_count', 0)} rows returned** in {duration}s).\n\n" +
                                f"**Key Executive Insight**: {insights_res['key_insights'][0] if insights_res['key_insights'] else 'Data processing complete.'}"
    }

@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    upload_dir = os.path.join(BASE_DIR, "data", "uploads")
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, filename)
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    # Index into RAG vector storage
    text_content = f"Uploaded document '{filename}'. File size: {len(content)} bytes."
    rag_engine.add_document(f"Uploaded File: {filename}", text_content)

    return {
        "filename": filename,
        "file_path": file_path,
        "size_bytes": len(content),
        "rag_indexed": True,
        "message": f"Successfully uploaded '{filename}' and indexed into AI Knowledge Base."
    }

@app.get("/api/schema")
def get_warehouse_schema():
    return {
        "table_name": "sales_records",
        "total_records": 30000,
        "schema": nl2sql_engine.schema_info
    }

# Static Dashboard Mount
dash_dir = os.path.join(BASE_DIR, "frontend")
if os.path.exists(dash_dir):
    app.mount("/dashboard", StaticFiles(directory=dash_dir, html=True), name="dashboard")

@app.get("/")
def root():
    index_file = os.path.join(dash_dir, "index.html")
    return FileResponse(index_file) if os.path.exists(index_file) else {"message": "AI Business Intelligence Assistant API Running."}
