import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ_API_KEY not found. Check your .env file in chatbot1.")

client = Groq(api_key=api_key)

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Always use earlier messages in this conversation when answering.",
    }
]

print("AI ChatBot STARTED (type 'exit' to quit, 'reset' to clear history)")

while True:
    question = input("Ask something: ").strip()

    if question.lower() == "exit":
        print("Exiting the chatbot. Goodbye!")
        break

    if question.lower() == "reset":
        messages = messages[:1]
        print("Conversation history cleared.\n")
        continue

    if not question:
        continue

    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.3,
    )

    reply = response.choices[0].message.content
    print(f"AI: {reply}\n")

    messages.append({"role": "assistant", "content": reply})
