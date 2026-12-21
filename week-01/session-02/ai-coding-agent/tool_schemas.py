TOOLS=[
 # Tool 1: List files
    {
        "type": "function",
        "name": "list_files",
        "description": "List all files in the current directory",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    },

     # Tool 2: Read a file
    {
        "type": "function",
        "name": "read_file",
        "description": "Read the content of an existing file",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {"type": "string"}
            },
            "required": ["filename"],
            "additionalProperties": False
        },
        "strict": True
    },

    # Tool 3: Create a file
    {
        "type": "function",
        "name": "write_file",
        "description": "Create a new file with content",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {"type": "string"},
                "content": {"type": "string"}
            },
            "required": ["filename", "content"],
            "additionalProperties": False
        },
        "strict": True
    }






]