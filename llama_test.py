import requests

# URL for the local Ollama API
url = "http://localhost:11434/api/generate"

# Prompt to send
prompt = "Write a short poem about the moon."

# Prepare request data
data = {
    "model": "llama3.1",
    "prompt": prompt,
    "stream": False
}

# Send POST request
response = requests.post(url, json=data)

# Parse JSON response
result = response.json()

# Print the output
print("Response from local LLaMA 3.1:")
print(result["response"])
