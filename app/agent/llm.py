"""
Thin wrapper around ChatGroq so the rest of the agent code just imports
`get_llm()` instead of re-reading config everywhere.
"""
from langchain_groq import ChatGroq

from app.config import settings


def get_llm(temperature: float = 0.2):
    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=settings.GROQ_MODEL,  # gemma2-9b-it
        temperature=temperature,
    )
