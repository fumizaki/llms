from fastapi import Depends
from src.application.single_call_rag.usecase import SingleCallRAGUseCase
from src.infrastructure.vector import VectorStore, InMemoryVectorStore
from src.infrastructure.llm.vector_generation.client import VectorGenerationClient
from src.infrastructure.llm.text_generation.client import TextGenerationClient

def implement_single_call_rag(
        vector_store: VectorStore = Depends(InMemoryVectorStore),
        vector_client: VectorGenerationClient = Depends(VectorGenerationClient),
        text_client: TextGenerationClient = Depends(TextGenerationClient)
    ):
    return SingleCallRAGUseCase(vector_store, vector_client, text_client)