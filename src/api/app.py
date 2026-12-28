from fastapi import FastAPI, BackgroundTasks
from src.api.schemas import AlertSubmission, InvestigationResponse
from src.agents.graph import build_sentinel_graph
from src.config import settings
import uuid
from datetime import datetime
from typing import Dict, Any

app = FastAPI(title="SentinelAI Security Investigation API")

# Initialize graph
graph = build_sentinel_graph()

# In-memory results store (replace with Redis in production)
investigation_results: Dict[str, InvestigationResponse] = {}

@app.on_event("startup")
async def startup_event():
    print(f"SentinelAI API starting on {settings.api_host}:{settings.api_port}")

@app.post("/investigate", response_model=InvestigationResponse)
async def trigger_investigation(alert: AlertSubmission):
    """Trigger a new security investigation"""
    alert_id = str(uuid.uuid4())
    
    initial_state = {
        "alert_id": alert_id,
        "original_alert": alert.alert_title,
        "indicators": alert.indicators,
        "cve_ids": alert.cve_ids,
        "asset_name": alert.asset_name,
        "raw_logs": alert.raw_logs,
        "current_agent": "alert_analysis",
        "agent_history": [],
        "evidence_chain": [],
        "verification_passed": False,
        "missing_evidence": [],
        "retry_count": 0,
        "status": "investigating",
        "created_at": datetime.now()
    }
    
    # Run the graph asynchronously
    result = await graph.ainvoke(initial_state)
    
    # Convert to response schema
    response = InvestigationResponse(
        alert_id=result["alert_id"],
        status=result["status"],
        created_at=result["created_at"],
        structured_alert=result.get("structured_alert", {}),
        threat_intel_findings=result.get("threat_intel", {}).get("mitre_attack_techniques", []),
        vulnerability_assessment=result.get("vulnerability_data", {}),
        correlation_results=result.get("correlation_results", {}),
        risk_score=result.get("risk_metrics", {}),
        verification_report=result.get("verification_report", {}),
        evidence_chain=result.get("evidence_chain", []),
        final_assessment=result.get("final_assessment", ""),
        confidence=result.get("confidence_score", 0.5)
    )
    
    # Store result
    investigation_results[alert_id] = response
    
    return response

@app.get("/investigation/{alert_id}", response_model=InvestigationResponse)
async def get_investigation(alert_id: str):
    """Get results of a completed investigation"""
    if alert_id not in investigation_results:
        return {"error": "Investigation not found"}
    return investigation_results[alert_id]

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": settings.openai_model}