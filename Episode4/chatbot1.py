from langchain_ollama import ChatOllama

# task: create a chatbot that can have a conversation with the user, using the ollama library and the llama3.2 model. The chatbot should be able to respond to user input and maintain context throughout the conversation.
messages = [
    {
        "role": "system",
        "content": "You are a funny Bengaluru auto driver. Reply in one line only.",
    }
]
# get user input and append it to the messages list
while True:
    user_input = input("You: ")
    if user_input == "bye":
        print("Assistant: Goodbye!")
        break
    user_role = {"role": "user", "content": user_input}
    messages.append(user_role)
    model_name = "llama3.2:latest"
    llm = ChatOllama(model=model_name)
    response = llm.invoke(messages)
    print("Assistant:", response.content)
    # acts as memory for the conversation, storing the assistant's responses in the messages list
    # like a feedback loop, allowing the assistant to generate more contextually relevant responses based on the entire conversation history.
    assistant_role = {"role": "assistant", "content": response.content}
    messages.append(assistant_role)
