from __future__ import annotations

from openai import OpenAI
from dotenv import load_dotenv
import os

from config import model_config

load_dotenv()

_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def answer_question(
    document_text: str,
    question: str,
    chat_history: list[dict[str, str]] | None = None,
) -> str:
    """
    Submit a document and question to the language model and return the answer.

    Maintains conversational context by including prior exchanges in the
    message history sent to the model.

    Args:
        document_text: The full text content of the uploaded document.
        question: The user's current question about the document.
        chat_history: A list of previous question/answer pairs from the
                      current session. Defaults to an empty list.

    Returns:
        A string containing the model's answer.

    Raises:
        RuntimeError: If the API call fails or returns an unexpected response.
    """
    if chat_history is None:
        chat_history = []

    messages: list[dict[str, str]] = [
        {
            "role": "system",
            "content": (
                f"{model_config.system_prompt}\n\n"
                f"Document:\n{document_text}"
            ),
        }
    ]

    for entry in chat_history:
        messages.append({"role": "user", "content": entry["question"]})
        messages.append({"role": "assistant", "content": entry["answer"]})

    messages.append({"role": "user", "content": question})

    try:
        response = _client.chat.completions.create(
            model=model_config.model,
            temperature=model_config.temperature,
            max_tokens=model_config.max_tokens,
            messages=messages,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise RuntimeError(
            f"Failed to get a response from the model: {e}"
        ) from e