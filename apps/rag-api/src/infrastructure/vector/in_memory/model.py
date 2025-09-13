from pydantic import BaseModel

class VectorPointPayload(BaseModel):
    text: str

class VectorPoint(BaseModel):
    id: str
    vector: list[float]
    payload: VectorPointPayload


class VectorCollection(BaseModel):
    points: list[VectorPoint]

    def __init__(self) -> None:
        super().__init__(points=[])

    def generate_id(self) -> str:
        return str(len(self.points) + 1)