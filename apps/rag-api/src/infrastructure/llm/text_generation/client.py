import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

class TextGenerationClient:
    def __init__(self):
        self.llm = ChatOpenAI(
            model="o3",
            api_key=OPENAI_API_KEY
        )

    def generate(self, messages: list[dict[str, str]]) -> str:
        response = self.llm.invoke(messages).text()
        return response
