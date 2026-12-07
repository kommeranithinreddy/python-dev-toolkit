import httpx
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"



data = {
    "model" : "openai/gpt-oss-20b",
    "messages" : [
        {
            "role" : "user",
            "content" : "Explain API in 2 sentences"
         }
]
}

headers = {"Authorization" : f"Bearer {api_key}",
           "Content-Type" : "application/json"}


try:
    response = httpx.post(
    url,
    headers = headers,
    json = data,
    timeout = 30
    )
    response.raise_for_status()
    result = response.json()
    print(result["choices"][0]["message"]["content"])

except httpx.HTTPStatusError as e:
    print(f"Http Status Error occured : {e}")
except httpx.TimeoutException as e:
    print(f"Time out error occured : {e}")
except httpx.NetworkError as e:
    print(f"Network Error occured : {e}")
except httpx.RequestError as e:
    print(f"Error occured : {e}")