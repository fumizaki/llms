from abc import ABC, abstractmethod
from typing import Union
from .in_memory import (
    VectorPoint,
    InMemoryVectorStore
)


class VectorStore(ABC):
    @abstractmethod
    def add(self, chunks: list[str], vectors: list[list[float]]):
        raise NotImplementedError()


    @abstractmethod
    def search(self, query_vector: list[float], top_k: int) -> list[Union[VectorPoint, dict]]:
        raise NotImplementedError()
