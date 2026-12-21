import json
from llm import call_llm
from tools import list_files, read_file, write_file

TOOL_MAP ={
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file
}



def run_agent(user_query):

    # maintain conversation history
    messages = [
        {
            "role": "user",
            "content": user_query
        }
    ]

    for step in range(10):
        # step 1 : ask LLM what to do
        response = call_llm(messages)
        # print('result',response)
        messages.extend(response.output)

        # Extract requested tools calls
        tools_calls = [item for item in response.output if item.type =="function_call"]

        # STEP 2 : Stop when no tool is requested 
        if not tools_calls:
            return response.output_text
        
        # step 3 : Execute requested tools
        for item in tools_calls:
            tool_name = item.name
            arguments = json.loads(item.arguments)
            print("Tool selected:", tool_name)
            print("Arguments:", arguments)

            # execute actual python functions
            result = TOOL_MAP[tool_name](**arguments)
            print("TOOL result", result)

            # step 4 : send tool result back to LLM/agent
            messages.append(
                {
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            }
            )

    return "Maximum interation reached"









