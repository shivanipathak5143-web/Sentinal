from langgraph.graph import StateGraph,END,START
from src.agents.state import SecurityState
from src.agents.nodes.alert_analysis import AlertAnalysisNode
from src.agents.nodes.threat_intelligence import ThreatIntelligenceNode
from src.agents.nodes.vulnerability import VulnerabilityAnalysisNode
from src.agents.nodes.correlation import CorrelationNode
from src.agents.nodes.risk_assessment import RiskAssessmentNode
from src.storage.graph_store import Neo4jStore
from src.storage.vector_store import VectorStore
import uuid
from datetime import datetime

graph_store=Neo4jStore()
vector_store=VectorStore()

class AlertAnalysisNode:
    def __init__(self,llm_client):
        self.llm_client=llm_client
    async def __call__(self,state):
    
def build_sentinal_graph():
    workflow=StateGraph(SecurityState)
    alert_node=AlertAnalysisNode(llm_client=None)
    threat_node=ThreatIntelligence(llm_client=None)
    vuln_node=VulnerabilityAnalysisNode(llm_client=None,graph_store=graph_store)
    risk_node = RiskAssessmentNode(llm_client=None)
    verification_node = VerificationNode(llm_client=None)
    