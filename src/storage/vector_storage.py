import chromadb
from chromadb.utils import embedding_functions
from typing import List, Dict, Any,Optional
from src.config import settings
import os

class VectorStore:
    def __init__(self):
        os.makedirs(settings.chroma_db_path,exist_ok=True)
        self.client=chromadb.PersistentClient(path=settings.chroma_db_path)

        self.embedding_function=embedding_functions.OpenAIEmbeddingFunction(
            api_key=settings.openai_api_key,
            model_name="text-embedding-3-large"
        )

        self.collection=self.client.get_or_create_collection(
            name=settings.chroma_collection_name,
            embedding_function=self.embedding_function
        )

    def add_documents(self,documents:List[str], metadatas:List[Dict],ids:List[str])->None:
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def semantic_search(self,query:str,n_results:int=5)->List[Dict]:
        results=self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return [
            {
                "document":results["documents"][0][i],
                "metadata":results["metadatas"][0][i],
                "distance":results["distances"][0][i]
            }
            for i in range(len(results["documents"][0]))
        ]

    def similarity_search_by_indicator(self,indicators:Lis[str])->List[Dict]:
        all_results=[]
        for indicator in indicators:
            query_results=self.semantic_search(
                f"indicator: {indicator} security incident",
                n_results=3
            )
            for r in query_results:
                r["matched_indicator"]=indicator
                all_results.append(r)
        return all_results