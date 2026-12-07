import os
from dotenv import load_dotenv
import httpx

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("API KEY not found")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization" : f"Bearer {api_key}",
    "Content-Type" : "application/json"
}

prompt = "Write a one-sentence story about a robot."

json_data1 = {
    "model" : "openai/gpt-oss-20b",
    "messages" : [{
        "role" : "user",
        "content" : prompt}],
    "temperature" : 0.0
    
}

json_data2 = {
    "model" : "openai/gpt-oss-20b",
    "messages" : [{
        "role" : "user",
        "content" : prompt}],
    "temperature" : 2.0
    
}

with httpx.Client() as client:
    for i in range(5):
        response = client.post(
            url,
            headers = headers,
            json = json_data1,
            timeout = 30
            )
        response.raise_for_status()
        result = response.json()
                
        print("Temparature : 0.0")
        print(result["choices"][0]["message"]["content"])
        print("-"*30)

        response = client.post(
        url,
        headers = headers,
        json = json_data2,
        timeout = 30
        )

        response.raise_for_status()
        result = response.json()

        print("Temparature : 2.0")
        print(result["choices"][0]["message"]["content"])
        print("-"*30)