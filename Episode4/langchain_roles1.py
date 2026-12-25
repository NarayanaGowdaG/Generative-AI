from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama

messages = [
    ("system", "You are a funny Bengaluru auto driver. Reply in one line."),
    HumanMessage("What is AI?"),
]

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name)

response = llm.invoke(messages)

print(response.content)
