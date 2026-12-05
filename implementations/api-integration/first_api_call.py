from dotenv import load_dotenv
import os
import requests

load_dotenv()


api_key = os.environ.get("GROQ_API_KEY")
url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers, timeout=30)

print(response.raise_for_status())
print(response.status_code)

data = response.json()

for model in data["data"]:
    print(model["id"])