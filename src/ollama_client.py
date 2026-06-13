"""
Client responsible for communication
with the local Ollama server.
"""

import requests

from config import (
    OLLAMA_BASE_URL,
    MODEL_NAME,
    REQUEST_TIMEOUT,
)

from logger import logger


class OllamaClient:

    def chat(self, messages):

        try:

            response = requests.post(
                f"{OLLAMA_BASE_URL}/api/chat",
                json={
                    "model": MODEL_NAME,
                    "messages": messages,
                    "stream": False,
                },
                timeout=REQUEST_TIMEOUT,
            )

            response.raise_for_status()

            return response.json()["message"]["content"]

        except requests.exceptions.Timeout:

            logger.error("Request timed out")

            return "Request timed out."

        except requests.exceptions.RequestException as error:

            logger.error(f"Request failed: {error}")

            return f"Error: {error}"