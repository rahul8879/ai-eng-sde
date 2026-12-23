import os

from openai import OpenAI
from tools_schema import TOOLS
from dotenv import load_dotenv
load_dotenv()

# ==================================================
# 1. OPENAI CONFIGURATION
# ==================================================

client = OpenAI()

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# ==================================================
# 2. LLM COMMUNICATION
# ==================================================


def call_llm(messages):
    """
    Send conversation history and available tool schemas
    to the OpenAI model.

    The LLM can return:
        1. A normal text response
        2. A function call request

    This function does not execute any tools.
    """

    response = client.responses.create(

        # Model responsible for decision-making
        model=MODEL,

        # User requirements and conversation history
        input=messages,

        # Describe the available tools
        tools=TOOLS,
    )

    return response

