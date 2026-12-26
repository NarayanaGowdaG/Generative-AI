from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

prompt_template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a friendly {subject} teacher. Explain simply in under 80 words, with one real-life example.",
        ),
        ("user", "{question}"),
    ]
)

model_name = "llama3.2:latest"

llm = ChatOllama(model=model_name)

parser = StrOutputParser()

response = parser.invoke(
    llm.invoke(
        prompt_template.invoke({"subject": "Physics", "question": "What is Gravity"})
    )
)

print(response)
