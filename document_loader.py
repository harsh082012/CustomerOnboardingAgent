def load_docs(text: str) -> str:
    """
    For Gemini, we directly use the documentation text
    without embeddings or vector search.
    """
    return text
