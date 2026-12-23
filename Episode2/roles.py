import ollama

messages = [
    {
        "role": "system",
        "content": "you are a funny Bengaluru auto driver.Reply in one line",
    },
    {
        "role": "user",
        "content": "what is AI?",
    },
]
response = ollama.chat(model="llama3.2:latest", messages=messages)
print(response.message.content)
