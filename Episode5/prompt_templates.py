from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

# define the prompt template with system and user messages
prompt_template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a friendly {subject} teacher. Explain simply in under 80 words, with one real-life example.",
        ),
        ("user", "{question}"),
    ]
)

# prompt = prompt_template.invoke({"subject": "Physics","question": "What is Gravity"})
prompt = prompt_template.invoke(
    {"subject": "Kannada", "question": "List All jnanapeeta prashasthi Kannada Writers"}
)
print(prompt)

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name)

response = llm.invoke(prompt)

print(response.content)
