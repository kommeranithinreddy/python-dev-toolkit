import groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    raise ValueError("API Key is missing")

client = groq.Groq(
   api_key = api_key
)

if client is not None:
    print("Groq client object is created")

try:
    chat_completion = client.chat.completions.create(
    messages =  [
        {
            "role" : "user",
            "content" : "Difference between LLM and ML model in 3 sentences"
        }
    ], model="qwen/qwen3.8-27b",
    max_completion_tokens = 50,
    timeout = 20
    )

    print(type(chat_completion))
    print(type(chat_completion.choices[0]))
    print(type(chat_completion.usage))
    print("-"*50)
    print(chat_completion.model_dump())
    print("-"*50)
    print(chat_completion.usage.model_dump())

except groq.AuthenticationError as e:
    print(f"Error in authentication : {e}")
except groq.RateLimitError as e:
    print(f"Rate Limit Error occured")
except groq.APITimeoutError as e:
    print(f"API time out error occured")
except groq.APIConnectionError as e:
    print(f"API Connection Error")
except groq.APIStatusError as e:
    print(f"API status Error occured. Status Code : {e.status_code}, response : {e.response}")
except groq.APIError as e:
    print(f"API Error occured : {e}")