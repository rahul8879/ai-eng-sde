import os
from openai import OpenAI
from tool_schemas import TOOLS
from dotenv import load_dotenv


load_dotenv()
client = OpenAI()


def call_llm(messages):
    response = client.responses.create(
    model="gpt-4.1-mini",
    input=messages,
    tools=TOOLS
     )
    return response