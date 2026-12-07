import httpx
import os
from dotenv import load_dotenv


load_dotenv()

headers = {
    "Content-Type" : "application/json",
    "Authorization" : f"Bearer {os.environ.get("GROQ_API_KEY")}"
}

request = httpx.get(
    "https://api.groq.com/openai/v1/models",
    headers = headers
)

print(request.json())