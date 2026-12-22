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
        