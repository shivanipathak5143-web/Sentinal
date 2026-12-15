from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    neo4j_uri:str=Field(default="bolt://localhost:7687")
    neo4j_user:str=Field(default="neo4j")
    neo4j_password:str=Field(default="password")

    chroma_db_path:str=Field(default="./data/chroma_db")
    chroma_collection_name:str=Field(default="sentinelai_collection")

    api_host:str=Field(default="0.0.0.0")
    api_port:int=Field(default=8000)
    api_debug:bool=Field(default=True)

    llm_provider:str=Field(default="openai")
    openai_api_key:str=Field(default="")
    openai_model:str=Field(default="gpt-4o-mini")

    redis_url:str=Field(default="redis://localhost:6379/0")

    class Config:
        env_file = ".env"
settings = Settings()