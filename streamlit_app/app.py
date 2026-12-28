import streamlit as st
import httpx
import pandas as pd
from datetime import datetime
import json

st.set_page_config(page_title="SentinelAI", layout="wide")

st.title(" SentinelAI - Autonomous Security Investigation Platform")

st.sidebar.header("New Investigation")
alert_title = st.sidebar.text_input("Alert Title", placeholder="Suspicious login from unusual IP")
indicators = st.sidebar.text_area("Indicators (IPs, domains, hashes)", 
                                   placeholder="192.168.1.100\nsuspicious-domain.com")
cve_ids = st.sidebar.text_input("CVE IDs (optional)", placeholder="CVE-2024-1234")
asset_name = st.sidebar.text_input("Affected Asset", placeholder="web-server-01")
submit_btn = st.sidebar.button("Start Investigation", type="primary")

if submit_btn:
    with st.spinner("Investigating alert... (this may take 30-60 seconds)"):
        try:
            response = httpx.post("http://localhost:8000/investigate", json={
                "alert_title": alert_title,
                "indicators": [i.strip() for i in indicators.split("\n") if i.strip()],
                "cve_ids": [c.strip() for c in cve_ids.split("\n") if c.strip()],
                "asset_name": asset_name
            })
            
            if response.status_code == 200:
                result = response.json()
                st.success(f"Investigation Complete! Alert ID: {result['alert_id']}")
                
                # Display results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Risk Assessment")
                    risk_data = result.get("risk_score", {})
                    st.metric("Overall Risk Score", f"{risk_data.get('overall_risk_score', 'N/A'):.2f}" if isinstance(risk_data.get('overall_risk_score'), float) else risk_data.get('overall_risk_score', 'N/A'))
                    st.metric("Confidence Score", f"{risk_data.get('overall_confidence', 0):.2f}")
                
                with col2:
                    st.subheader("Evidence Chain")
                    for step in result.get("evidence_chain", []):
                        st.write(f"**{step['step']}**: {step['output']}")
                
                st.subheader("Final Assessment")
                st.write(result.get("final_assessment", "No assessment"))
                
            else:
                st.error(f"Error: {response.text}")
        except Exception as e:
            st.error(f"Investigation failed: {str(e)}")

# Section for viewing past investigations
st.markdown("---")
st.header("Past Investigations")

if investigation_results := httpx.get("http://localhost:8000/").json():
    if "investigations" in investigation_results:
        for inv in investigation_results["investigations"]:
            st.expander(f"{inv['alert_id'][:8]}... - {inv['status']}")