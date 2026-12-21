from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv  
load_dotenv()  # Load environment variables from .env file
client = OpenAI()

def write_file(filename, content):
    Path(filename).write_text(content)
    return f"File {filename} created successfully"


# Step 1: Generate code
response = client.responses.create(
    model="gpt-4.1-mini",
    input="""
    Write a Python function to split expenses
    equally among friends.
    Return only Python code without markdown.
    """
)

generated_code = response.output_text

# Step 2: Execute the tool
result = write_file(
    "expense.py",
    generated_code
)

print(result)