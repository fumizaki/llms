from fastapi import FastAPI
import uvicorn

from src.presentation.controller import single_call_rag

api = FastAPI()

@api.get("/health")
async def health_check():
    return {"status": "ok"}

api.include_router(single_call_rag.router)

if __name__ == "__main__":
    uvicorn.run(api, host="0.0.0.0", port=8000)