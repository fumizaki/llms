import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

class VectorGenerationClient:
    def __init__(self):
        self.llm = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=OPENAI_API_KEY
        )
        self.splitter = RecursiveCharacterTextSplitter()

    def split(self, text: str) -> list[str]:
        return self.splitter.split_text(text)

    def generate(self, text: str) -> list[float]:
        vector = self.llm.embed_query(text)
        return vector