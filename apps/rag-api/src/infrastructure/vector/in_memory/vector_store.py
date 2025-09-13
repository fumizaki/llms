import numpy as np
from scipy.spatial.distance import cosine
from .model import VectorCollection, VectorPoint, VectorPointPayload



class InMemoryVectorStore:
    
    def __init__(self):
        self.collection: VectorCollection = VectorCollection()

    def add(self, chunks: list[str], vectors: list[list[float]]):
        if len(chunks) != len(vectors):
            raise ValueError("chunks and vectors must have the same length")
        for chunk, vector in zip(chunks, vectors):
            self.collection.points.append(
                VectorPoint(
                    id=self.collection.generate_id(),
                    vector=vector,
                    payload=VectorPointPayload(text=chunk)
                )
            )

    def search(self, query_vector: list[float], top_k: int) -> list[VectorPoint]:
        if not self.collection.points:
            raise ValueError("The vector store is empty.")
        
        if top_k <= 0:
            raise ValueError("top_k must be a positive integer.")
        
        if top_k > len(self.collection.points):
            top_k = len(self.collection.points)
        
        similarities = []
        for point in self.collection.points:
            similarities.append(1 - cosine(point.vector, query_vector))
            
        sorted_indices = np.argsort(similarities)[-top_k:][::-1]
        references = [self.collection.points[i] for i in sorted_indices]
        return references