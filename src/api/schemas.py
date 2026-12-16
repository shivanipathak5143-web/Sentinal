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
    