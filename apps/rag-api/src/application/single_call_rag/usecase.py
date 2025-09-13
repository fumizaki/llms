from src.infrastructure.vector import VectorStore
from src.infrastructure.llm.vector_generation.client import VectorGenerationClient
from src.infrastructure.llm.text_generation.client import TextGenerationClient

class SingleCallRAGUseCase:
    def __init__(
            self,
            vector_store: VectorStore, 
            vector_client: VectorGenerationClient,
            text_client: TextGenerationClient
        ):
        self.vector_store = vector_store
        self.vector_client = vector_client
        self.text_client = text_client

    def index(self, text: str):
        chunks = self.vector_client.split(text)
        vectors = []
        for chunk in chunks:
            vector = self.vector_client.generate(chunk)
            vectors.append(vector)
        self.vector_store.add(chunks, vectors)

    def search(self, query: str):
        query_vector = self.vector_client.generate(query)
        references = self.vector_store.search(query_vector, top_k=3)

        system_prompt = "You are a helpful assistant that provides information based on the provided context."
        for i, ref in enumerate(references):
            system_prompt += f"\nContext {i+1}: {ref.payload.text}"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query}
        ]

        answer = self.text_client.generate(messages)
        return answer
