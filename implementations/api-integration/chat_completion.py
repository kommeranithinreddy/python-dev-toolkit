from dotenv import load_dotenv
import httpx
import os

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")


url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization" : f"Bearer {api_key}",
    "Content-Type" : "application/json" 
}

payload = {
    "model" : "openai/gpt-oss-20b",
    "messages" : [
        {
            "role" : "user",
            "content" : "what is llm .explain in 3 sentences."
         }
    ] 
}

response = httpx.post(
    url,
    headers = headers,
    json = payload,
    timeout = 30
)

response.raise_for_status()

data = response.json()
print(data["choices"][0]["message"]["content"])

usage = data["usage"]
print("Input tokens:", usage["prompt_tokens"])
print("Output tokens:", usage["completion_tokens"])
print("Total tokens:", usage["total_tokens"])