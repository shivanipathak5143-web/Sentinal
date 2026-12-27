from fastapi import FastAPI,BackgroundTasks
from src.api.schemas import AlertSubmission,InvestigationResponse
from src.agents.graph import build_sentinel_graph
import uuid
from datetime import datetime
from typing import Dict,Any

app=FastAPI(title="SentinalAI Security Investigation API")

graph=build_sentinel_graph()

investigation_results:Dict[str,InvestigationResponse]={}

@app.on_event("startup")
async def startup_event():
    print(f"SentinelAI API starting on {settings.api_host}:{settings_api_port}")
    