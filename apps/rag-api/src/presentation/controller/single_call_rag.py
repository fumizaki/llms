from fastapi import APIRouter, Depends
from src.presentation.dependency.single_call_rag import implement_single_call_rag
from src.application.single_call_rag.usecase import SingleCallRAGUseCase


router = APIRouter()

@router.get("/what-is-python")
async def get_what_is_python(usecase: SingleCallRAGUseCase = Depends(implement_single_call_rag)):
    text = """
    Python is a high-level, interpreted programming language known for its readability and versatility. It supports multiple programming paradigms, including procedural, object-oriented, and functional programming. Python has a large standard library and a vibrant ecosystem of third-party packages, making it suitable for a wide range of applications such as web development, data analysis, artificial intelligence, scientific computing, and automation.

    Key features of Python include:
    1. Easy to Learn and Use: Python's syntax is clear and concise, making it accessible for beginners.
    2. Interpreted Language: Python code is executed line by line, which facilitates debugging and rapid development.
    3. Dynamically Typed: Variable types are determined at runtime, allowing for flexibility in coding.
    4. Extensive Libraries: Python boasts a vast collection of libraries and frameworks that extend its capabilities.
    5. Cross-Platform: Python runs on various operating systems, including Windows, macOS, and Linux.
    6. Strong Community: Python has a large and active community that contributes to its growth and provides support.
"""

    query = "Pythonとは何ですか?"

    usecase.index(text)
    res = usecase.search(query)
    return {"result": res}
