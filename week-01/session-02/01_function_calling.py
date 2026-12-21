from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv  
load_dotenv()  # Load environment variables from .env file
client = OpenAI()

def write_file(filename, content):
    Path(filename).write_text(content)
    return f"File {filename} created successfully"

def read_file(filename):
    return 'working'



# tool schema --> 
tools= [
    {
        "type": "function",
        "name": "read_file",
        "description": "Read the content of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {"type": "string"}
            },
            "required": ["filename"],
            "additionalProperties": False
        },
        "strict": True

    }


]

# tools


response = client.responses.create(
    model="gpt-4.1-mini",
    input="""hi how are you""",
    tools=tools


)

print(response.output)


# without ===? Please upload the `expense.py` file, and I will read its contents for you.

#with tools

# [ResponseFunctionToolCall(arguments='{"filename":"expense.py"}',
#                            call_id='call_zvcS8BfftLWAfHvxd2PabkTc', 
#                            name='read_file', type='function_call',
#                              id='fc_0fee7ccfcfcf9960006b29415a591487d082ab3abf8126eb09', 
#                           async_=None, caller=None, namespace=None, status='completed')]




# There are three important observations:
# 1. The Agent selected the function.
# 2. The Agent extracted the filename/arguments from natural language.
# 3. The Agent did not execute the function.


# Agent loop concept ===> Agentic pattern ===? Python 
# 