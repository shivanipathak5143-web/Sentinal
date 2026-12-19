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
    