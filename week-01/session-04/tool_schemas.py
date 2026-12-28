def tool(name, description, **params):
    return {"type": "function", "name": name, "description": description,
            "parameters": {"type": "object",
                           "properties": {k: {"type": "string", "description": v} for k, v in params.items()},
                           "required": list(params), "additionalProperties": False},
            "strict": True}




TOOLS = [
    tool("list_files", "List workspace source files"),
    tool("read_file", "Read a file", filename="path"),
    tool("write_file", "Create a new file", filename="path", content="text"),
    tool("edit_file", "Replace one exact existing block", filename="path", old_text="text", new_text="text"),
    tool("search_code", "Find keyword in files", keyword="text"),
    tool("run_python", "Run a Python script in Docker", filename="path"),
    # Only three new tools in today's class.
    tool("create_directory", "Create a relative folder", directory="path"),
    tool("start_application", "Start backend.main:app on localhost:8000; human approval"),
    tool("stop_application", "Stop application before editing or restarting"),
]
