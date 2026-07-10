
import ollama

def chat(message: list, system: str = '') -> str: 
    all_messages = []
    if system:
        all_messages.append({"role": "system", "content": system})
    all_messages += message

    response = ollama.chat(
        model="llama3",
        messages=all_messages
    )

    return response['message']['content']