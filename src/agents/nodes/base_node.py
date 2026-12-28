from typing import Dict, Any, Protocol

class BaseNode(Protocol):
    def __init__(self, llm_client, node_name: str) -> None:
        ...

    async def execute(self, state: Dict) -> Dict[str, Any]:
        ...

    async def _store_in_graph(self, alert_id: str, structured_alert: Dict, threat_intel: Dict, vulnerabilities: Dict) -> None:
        """Store intermediate results in graph store"""
        pass

    async def _semantic_lookup(self, indicator: str) -> List[str]:
        """Lookup related indicators"""
        pass

    async def _create_incident_view(self, alert_id: str, threat_intel: Dict, vulnerabilities: Dict, related_incidents: List[str]) -> Dict:
        """Create unified incident view"""
        pass