from pydantic import BaseModel, Field
from typing import List, Optional,Dict,Any
from datetime import datetime

class AlertSubmission(BaseModel):
    alert_title:str=Field(..., description="Title/descriptor of the alert")
    indicators:List[str]=Field(default=[], description="IPs, domains, hashes")
    cve_ids:List[str]=Field(default=[],description="Related CVE identifiers")
    asset_name:Optional[str]=Field(default=None, description="Affected system/service")
    raw_logs:Optional[str]=Field(default=None, description="Relevant log snippets")

class InvestigationResponse(BaseModel):
    alert_id:str
    status:str
    created_at:datetime
    structured_alert:Dict[str,Any]
    threat_intel_findings:List[Dict[str,Any]]
    vulnerability_assessment:List[Dict[str,Any]]
    correlation_results:Dict[str,Any]
    verification_report:Dict[str,Any]
    evidence_chain:Dict[str,Any]
    final_assessment:str
    confidence:float