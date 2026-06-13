"""
Main chatbot application.
"""

from ollama_client import OllamaClient
from logger import logger


def main():

    logger.info("Application started")

    print("Local AI Chatbot")
    print("Type 'exit' to quit")

    client = OllamaClient()

    conversation = []

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":

            logger.info("Application stopped")

            break

        logger.info(f"User: {user_input}")

        conversation.append(
            {
                "role": "user",
                "content": user_input,
            }
        )

        response = client.chat(conversation)

        logger.info(f"Assistant: {response}")

        print("\nAssistant:")
        print(response)

        conversation.append(
            {
                "role": "assistant",
                "content": response,
            }
        )


if __name__ == "__main__":
    main()