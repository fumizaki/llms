# RAG API
This is a simple API for a Retrieval-Augmented Generation (RAG) system. It allows you to interact with a RAG model via HTTP requests.

## Prerequisites
- Python 3.11 or higher
- uv (Python package installer)

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
    cd <repository-directory>/apps/rag-api
    ```
2. Install the required dependencies:
   ```bash
   uv install
   ```
3. Set up your environment variables:
   - `OPENAI_API_KEY`: Your OpenAI API key.

## Usage
1. Start the API server:
   ```bash
   uv run main.py
   ```
2. The API will be available at `http://localhost:8000` or Swagger UI for documentation at `http://localhost:8000/docs`.



