from .base_node import BaseNode
from neo4j import GraphDatabase
from src.config import settings
from typing import Dict, Any, List
import json

class CorrelationNode(BaseNode):
    def __init__(self, llm_client, graph_store):
        super().__init__(llm_client, "correlation")
        self.graph_store = graph_store
    
    async def execute(self, state: Dict) -> Dict:
        alert_id = state.get("alert_id")
        structured_alert = state.get("structured_alert", {})
        threat_intel = state.get("threat_intel", {})
        vulnerabilities = state.get("vulnerability_data", {})
        
        self._store_in_graph(alert_id, structured_alert, threat_intel, vulnerabilities)
        
        correlated = self.graph_store.get_subgraph(alert_id, depth=3)
        
        indicators = state.get("indicators", [])
        related_incidents = []
        for indicator in indicators:
            matches = await self._semantic_lookup(indicator)
            related_incidents.extend(matches)
        
        return {
            "correlation_results": {
                "graph_subgraph": correlated,
                "related_incidents": related_incidents,
                "unified_incident_view": self._create_incident_view(
                    alert_id, threat_intel, vulnerabilities, related_incidents
                )
            },
            "current_agent": "risk_assessment"
        }