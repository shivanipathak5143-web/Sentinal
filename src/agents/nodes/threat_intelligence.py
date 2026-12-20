from .base_node import BaseNode
import httpx
from typing import Dict,Any,List

class ThreatIntelligenceNode(BaseNode):
    def __init__(self,llm_client):
        super().__init__(llm_client,"threat_intelligence")
    async def execute(self,state:Dict)->Dict:
        structured_alert=state.get("structured_alert",{})
        indicators=state.get("indicators",[])
        category=structured_alert.get("category","other")

        threat_intel=await self._query_mitre_attack(category)
        past_incidents=await self._search_past_incidents(indicators)
        stix_findings=await self._query_stix_feeds(threat_intel)

        findings={
            "mitre_attack_techniques":threat_intel,
            "similar_past_incidents":past_incidents,
            "stix_threat_reports":stix_findings,
            "overall_confidence":self._calculate_confidence(threat_intel,past_incidents)
        }

        return {
            "threat_intel":findings,
            "current_agent":"vulnerability_analysis",
            "verification_needed":self._needs_verification(findings)
        }