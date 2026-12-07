import httpx
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API Key not found")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization" : f"Bearer {api_key}",
    "Content-Type" : "application/json"
}

prompt = "Write a one-sentence story about a robot."

json_input = {
    "model" : "openai/gpt-oss-20b",
    "messages" : [{
        "role" : "system",
        "content" : "You are a general purpose chat bot assistant."
    },
    {
        "role" : "user",
        "content" : prompt
    }],
    "max_completion_tokens" : 50, #limits generated completion tokens.
    "temperature" : 1.0, #controls randomness
    "top_p": 0.9  # Model consider the result of token with probability mass
}

try:
    response = httpx.post(
    url,
    headers = headers,
    json = json_input,
    timeout = 20
    )

    response.raise_for_status()
    result = response.json()
    print(f"output : {result['choices'][0]['message']['content']}")
    print(f"completion tokens : {result['usage']['completion_tokens']}")
    print(f"usage : {result['usage']}")
    print(f"finish reason : {result['choices'][0]['finish_reason']}")


except httpx.HTTPStatusError as e:
    print(f"HTTP status Error occured : {e}")
except httpx.TimeoutException as e:
    print(f"Time out occured : {e}")
except httpx.NetworkError as e:
    print(f"Network Error occured : {e}")
except httpx.RequestError as e:
    print(f"Error occured : {e}") 



