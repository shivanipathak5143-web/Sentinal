from neo4j import GraphDatabase
from src.config import settings
from typing import Dict,Any,List
import os

class Neo4jStore:
    def __init__(self):
        self.driver=GraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user,settings.neo4j_password)
        )
    def close(self):
        self.driver.close()
    
    def create_alert_node(self,alert_id:str,structured_data:Dict)->None:
        with self.driver.session() as session:
            session.run("""
            MERGE (a:Alert {alert_id: $alert_id})
            SET a.title=$title,
            a.category=$category,
            a.severity=$severity,
            a.timestamp=$timestamp,
            a.indicators=$indicators
            """, alert_id=alert_id,**structured_data)

    def create_threat_intel_node(self,intel_id:str,data:Dict)->None:
        with self.driver.session() as session:
            session.run("""
            MERGE (t:ThreatIntel {intel_id: $intel_id})
            SET t.title=$title,
            t.source=$source,
            t.tlp=$tlp,
            t.description=$description,
            t.confidence=$confidence
            """, intel_id=intel_id,**data)

    def link_alert_to_intel(self,alert_id:str,intel_id:str,relation_type:str="REFERENCES")->None:
        with self.driver.session() as session:
            session.run("""
            MATCH (a:Alert {alert_id: $alert_id}), (t:ThreatIntel {intel_id: $intel_id})
            MERGE (a)-[r:"""+relation_type+"""]->(t)
            """, alert_id=alert_id,intel_id=intel_id)

    def create_asset_node(self,asset_name:str,ip_address:str)->None:
        with self.driver.session() as session:
            session.run("""
            MERGE (as:Asset {name: $asset_name})
            SET as.ip_address=$ip_address
            """, asset_name=asset_name,ip_address=ip_address)

    def query_related_entities(self,alert_id:str)->List[Dict]:
        with self.driver.session() as session:
            result=session.run("""
            MATCH (a:Alert {alert_id: $alert_id})-[r]->(related)
            RETURN related, collect({type:type(r),target:labels(related)[0],properties:properties(related)}) as connections
            """, alert_id=alert_id)
            return [dict(record) for record in result]

    def get_subgraph(self,alert_id:str,depth:int=2)->Dict:
        with self.driver.session() as session:
            result=session.run("""
            MATCH (a:Alert {alert_id:$alert_id})
            CALL apoc.path.subgraphAll(a,{maxLevel:$depth})
            YIELD nodes,relationships
            RETURN 
            [n IN nodes | {id:id(n), labels:labels(n), props:properties(n)}] as nodes,
            [r IN relationships | {start:id(startNode(r)), end:id(endNode(r)),type:type(r),props:properties(r)}] as relationships
            """, alert_id=alert_id, depth=depth)
            record=list(result)[0]
            return {
                "nodes":record["nodes"],
                "relationships":record["relationships"]
            }