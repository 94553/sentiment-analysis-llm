import os
from google import genai

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise EnvironmentError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=api_key)
resp = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Write a 3-line poem about monsoon trains in Mumbai."
)
print(resp.text)
