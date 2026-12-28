import ollama

history = []

while True:
    message = input("You: ")

    if message.lower() == "bye":
        break

    history.append({"role": "user", "content": message})

    response = ollama.chat(
        model="llama3.2:1b",
        messages=history
    )

    reply = response["message"]["content"]

    history.append({"role": "assistant", "content": reply})

    print("AI:", reply)