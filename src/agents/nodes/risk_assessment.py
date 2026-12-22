from .base_node import BaseNode
from typing import Dict,Any

class RiskAssessmentNode(BaseNode):
    def __init__(self,llm_client):
        super().__init__(llm_client,"risk_assessment")

    async def execute(self,state:Dict)->Dict:
        strcutured_alert=state.get("structured_alert",{})
        threat_intel=state.get("threat_intel",{})
        vulnerabilities=state.get("vulnerability_data",{})
        correlation=state.get("correlation_results",{})

        