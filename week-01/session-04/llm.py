import os
from tool_schemas import TOOLS
from dotenv import load_dotenv
load_dotenv()

def call_llm(messages):
    from openai import OpenAI
    return OpenAI(timeout=120, max_retries=1).responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        input=messages, tools=TOOLS
    )
