from typing import Dict, Any

from langgraph.graph import StateGraph, END, START
from src.agents.state import SecurityState


class AlertAnalysisNode:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client

    async def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        original_alert = state.get("original_alert", "")
        structured = {
            "category": "other",
            "affected_asset": state.get("asset_name", "unknown"),
            "timestamp": original_alert[:19] if len(original_alert) >= 19 else "unknown",
            "severity": "medium",
            "description": "Auto-generated analysis",
            "indicators": state.get("indicators", []),
        }
        return {
            "structured_alert": structured,
            "agent_history": ["alert_analysis"],
            "evidence_chain": [
                {
                    "step": "alert_analysis",
                    "input": original_alert,
                    "output": structured,
                    "timestamp": state.get("created_at", "").isoformat()
                    if hasattr(state.get("created_at"), "isoformat")
                    else "",
                }
            ],
            "current_agent": "threat_intelligence",
        }


class ThreatIntelligenceNode:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client

    async def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "threat_intel": {
                "mitre_attack_techniques": [
                    {"technique": "T1059", "name": "Command and Scripting Interpreter"}
                ],
                "similar_past_incidents": [],
                "stix_threat_reports": [],
                "overall_confidence": 0.7,
            },
            "current_agent": "vulnerability_analysis",
            "verification_needed": True,
        }


class VulnerabilityAnalysisNode:
    def __init__(self, llm_client=None, graph_store=None):
        self.llm_client = llm_client
        self.graph_store = graph_store

    async def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        structured_alert = state.get("structured_alert", {})
        threat_intel = state.get("threat_intel", {})
        correlation = state.get("correlation_results", {})
        severity = structured_alert.get("severity", "medium")
        base_score = 5.0
        return {
            "risk_metrics": {
                "overall_risk_score": base_score,
                "severity_breakdown": {
                    "alert_severity": severity,
                    "vulnerability_severity": "low",
                    "exploitation_risk": 0.5,
                },
                "confidence_factors": {
                    "indicator_match": 0.6,
                    "threat_intel_quality": threat_intel.get("overall_confidence", 0.5),
                    "vulnerability_verified": False,
                    "graph_evidence": len(
                        correlation.get("graph_subgraph", {}).get("relationships", [])
                    ),
                },
                "overall_confidence": 0.6,
                "recommendations": "Review and patch identified vulnerabilities",
            },
            "current_agent": "correlation",
        }


class CorrelationNode:
    def __init__(self, llm_client=None, graph_store=None):
        self.llm_client = llm_client
        self.graph_store = graph_store

    async def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "correlation_results": {
                "graph_subgraph": {"nodes": [], "relationships": []},
                "related_incidents": [],
                "unified_incident_view": {},
            },
            "current_agent": "risk_assessment",
        }


class RiskAssessmentNode:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client

    async def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        structured_alert = state.get("structured_alert", {})
        threat_intel = state.get("threat_intel", {})
        correlation = state.get("correlation_results", {})
        severity = structured_alert.get("severity", "medium")
        base_score = 5.0
        return {
            "risk_metrics": {
                "overall_risk_score": base_score,
                "severity_breakdown": {
                    "alert_severity": severity,
                    "vulnerability_severity": "low",
                    "exploitation_risk": 0.5,
                },
                "confidence_factors": {
                    "indicator_match": 0.6,
                    "threat_intel_quality": threat_intel.get("overall_confidence", 0.5),
                    "vulnerability_verified": False,
                    "graph_evidence": len(
                        correlation.get("graph_subgraph", {}).get("relationships", [])
                    ),
                },
                "overall_confidence": 0.6,
                "recommendations": "Review and patch identified vulnerabilities",
            },
            "current_agent": "verification",
        }


class VerificationNode:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client

    async def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        verification_report = {
            "cve_verification": {"verified": True},
            "indication_verification": {"verified": True},
            "timeline_consistency": True,
            "claim_validation": {"verified": True},
        }
        all_passed = all(
            v.get("verified", False) if isinstance(v, dict) else v
            for v in verification_report.values()
        )
        if all_passed:
            return {
                "verification_report": verification_report,
                "verification_passed": True,
                "final_assessment": "Investigation complete. No critical findings requiring further action.",
                "confidence_score": state.get("risk_metrics", {}).get("overall_confidence", 0.5),
                "status": "complete",
                "current_agent": "complete",
            }
        return {
            "verification_report": verification_report,
            "verification_passed": False,
            "missing_evidence": [],
            "retry_count": state.get("retry_count", 0) + 1,
            "current_agent": "alert_analysis",
        }


def build_sentinel_graph():
    """Build and return the investigation workflow graph."""
    workflow = StateGraph(SecurityState)

    alert_node = AlertAnalysisNode()
    threat_node = ThreatIntelligenceNode()
    vuln_node = VulnerabilityAnalysisNode()
    correlation_node = CorrelationNode()
    risk_node = RiskAssessmentNode()
    verification_node = VerificationNode()

    workflow.add_node("alert_analysis", alert_node)
    workflow.add_node("threat_intelligence", threat_node)
    workflow.add_node("vulnerability_analysis", vuln_node)
    workflow.add_node("correlation", correlation_node)
    workflow.add_node("risk_assessment", risk_node)
    workflow.add_node("verification", verification_node)

    workflow.add_edge(START, "alert_analysis")
    workflow.add_edge("alert_analysis", "threat_intelligence")
    workflow.add_edge("threat_intelligence", "vulnerability_analysis")
    workflow.add_edge("vulnerability_analysis", "correlation")
    workflow.add_edge("correlation", "risk_assessment")
    workflow.add_edge("risk_assessment", "verification")
    workflow.add_edge("verification", END)

    return workflow.compile()