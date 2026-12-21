
from openai import OpenAI
from dotenv import load_dotenv  
load_dotenv()  # Load environment variables from .env file
client = OpenAI()

# def call_llm(message):
#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": message}],
#     )
#     return response


# print(call_llm("who are you??"))


requirement = """
Write a Python function that splits an
expense equally among a group of people.

Return only Python code.
"""

response = client.responses.create(
       model = "gpt-4.1-mini",
       input = requirement,

)

print(response.output_text)

# identify the limitations ??
# is it generated the python files ?? No
# it has not executed the generatd code??
# it has not tested the generated function
# it has not developed the application.``



# ====? tools ====? tool calling

# ll
