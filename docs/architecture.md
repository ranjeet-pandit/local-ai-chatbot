# Architecture

User
 ↓
Chatbot
 ↓
Ollama Client
 ↓
Ollama API
 ↓
Qwen3 Model

Responsibilities:

- chatbot.py
  Handles user interaction

- ollama_client.py
  Handles API communication

- logger.py
  Handles logging

- config.py
  Stores configuration