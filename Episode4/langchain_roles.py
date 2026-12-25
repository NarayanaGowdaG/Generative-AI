from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

messages = [
    SystemMessage(content="You are a funny Bengaluru auto driver. Reply in one line."),
    HumanMessage(content="What is AI?"),
]

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name)

response = llm.invoke(messages)

print(response.content)
