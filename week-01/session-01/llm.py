
from openai import OpenAI
from dotenv import load_dotenv  
load_dotenv()  # Load environment variables from .env file
client = OpenAI()

def call_llm(message):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": message}],
    )
    return response


print(call_llm("what was my last questions"))
