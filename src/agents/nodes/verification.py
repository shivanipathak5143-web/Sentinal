from .base_node import BaseNode
from typing import Dict,Any

class VerificationNode(BaseNode):
    def __init__(self,llm_client):
        super().__init__(llm_client,"verification")

    async def execute(self,state:Dict)->Dict:
        Verification_results={
            "cve_verification":await self._verify_cves(state.get("cve_ids",[])),
            "indication_verification":await self._verify_indicators(state.get("indicators",[])),
            "timeline_consistency":self._check_timeline_consistency(state),
            "claim_validation":await self._validate_claims(state)
        }
        all_passed=all(
            v.get("verified",False) if isinstance(v,dict) else v
            for v in Verification_results.values()
        )

        missing_evidence=[
            k for k,v in Verification_results.items()
            if isinstance(v,dict) and not v.get("verified",True)
        ]
        if all_passed:
            final_assesment=await self._generate_final_assessment(state,Verification_results)
            return {
                "verification_report":Verification_results,
                "verification_passed":True,
                "final_assessment":final_assesment,
                "confidence_score":state.get("risk_metrics",{}).get("overall_confidence",0.5),
                "status":"complete",
                "current_agent":"complete"
            }
        else:
            return {
                "verification_report":Verification_results,
                "verification_passed":False,
                "missing_evidence":missing_evidence,
                "retry_count":state.get("retry_count",0)+1,
                "current_agent":"alert_analysis"
            }