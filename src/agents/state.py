from typing import Annotated, Dict, Any, List, Optional,TypedDict,Literal
import operator
from datetime import datetime

class SecurityState(TypedDict):
    alert_id:str
    original_alert:str
    indicators:List[str]
    cve_ids:List[str]
    asset_name:Optional[str]
    raw_logs:Optional[str]

    structured_alert:Optional[Dict[str,Any]]
    threat_intel:Optional[Dict[str,Any]]
    vulnerability_data:Optional[Dict[str,Any]]
    correlation_results:Optional[Dict[str,Any]]
    risk_metrics:Optional[Dict[str,Any]]
    verification_report:Optional[Dict[str,Any]]

    