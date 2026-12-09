
import ollama

response = ollama.chat(
    model="qwen3.5:9b",
    messages=[
        {
            "role": "user",
            "content": "Explain embedding models in simple words."
        }
    ]
)

print(response["message"]["content"])
