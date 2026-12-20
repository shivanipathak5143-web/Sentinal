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
        