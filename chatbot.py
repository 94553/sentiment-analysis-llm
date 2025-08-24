import os
from google import genai

# Initialize Gemini client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# Choose model
model_name = "gemini-2.0-flash"

print("💬 Gemini AI Chatbot (type 'quit' to exit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        print("👋 Goodbye!")
        break

    # Send the prompt to Gemini
    resp = client.models.generate_content(
        model=model_name,
        contents=user_input
    )

    # Show Gemini's reply
    print("Gemini:", resp.text)
