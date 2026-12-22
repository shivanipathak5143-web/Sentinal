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

        severity=structured_alert.get("severity","medium")
        cve_security=self._max_cve_severity(vulnerabilities.get("cve_details",[]))
        exploitation_likelihood=vulnerabilities.get("exploitation_likelihood",0.5)
        past_incidents_count=len(correlation.get("related_incidents",[]))

        base_score=self._calculate_risk_score(
            severity=severity,
            cve_security=cve_security,
            exploitation_likelihood=exploitation_likelihood,
            similar_incidents=past_incidents_count
        )

        confidence_factors={
            "indicator_match":self._indicator_match_confidence(state.get("indicators",[])),
            "threat_intel_quality":threat_intel.get("overall_confidence",0.5),
            "vulnerability_verified":self._verify_cve_existence(vulnerabilities),
            "graph_evidence":len(correlation.get("graph_subgraph",{}).get("relationships",[]))
        }

        overall_confidence=self._weighted_average(confidence_factors)

        return{
            "risk_metrics":{
                "overall_risk_score":base_score,
                "severity_breakdown":{
                    "alert_severity":severity,
                    "vulnerability_severity":cve_security,
                    "exploitation_risk":exploitation_likelihood
                },
                "confidence_factors":confidence_factors,
                "overall_confidence":overall_confidence,
                "recommendations":self._generate_recommendations(base_score,severity)
            },
            "current_agent":"verification"
        }