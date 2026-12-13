
import gradio as gr
import requests

API_URL = "http://127.0.0.1:8080/v1/chat/completions"


def chat(message, history):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Give simple and clear answers."
        }
    ]

    # Keep recent conversation history
    for item in history[-8:]:
        if item["role"] in ["user", "assistant"]:
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

    # Add current user message
    messages.append({
        "role": "user",
        "content": message
    })

    data = {
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 150
    }

    try:
        response = requests.post(
            API_URL,
            json=data,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        answer = result["choices"][0]["message"]["content"]

        return answer

    except requests.exceptions.RequestException as e:
        return f"Connection error: {e}"


# Create chatbot interface
demo = gr.ChatInterface(
    fn=chat,
    title="My Offline AI Chatbot",
    description="Powered by Qwen2.5 running locally",
    type="messages"
)

# Launch on localhost
demo.launch(
    server_name="127.0.0.1",
    server_port=7860,
    share=False
)
