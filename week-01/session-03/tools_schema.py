# ==================================================
# 1. REUSABLE TOOL SCHEMA BUILDER
# ==================================================

def build_tool_schema(name, description, properties):
    """
    Generate a function tool schema for OpenAI.

    Parameters:
        name: Python function name
        description: Purpose of the function
        properties: Function parameter definitions
    """

    return {
        "type": "function",
        "name": name,
        "description": description,

        "parameters": {
            "type": "object",
            "properties": properties,

            # Make all defined parameters mandatory
            "required": list(properties.keys()),

            # Reject unexpected parameters
            "additionalProperties": False
        },

        # Enforce schema adherence
        "strict": True
    }


def string_param(description):
    """Create a reusable string parameter definition."""

    return {
        "type": "string",
        "description": description
    }


FILES_TOOLS = [
    # Tool 1: Discover existing files
    build_tool_schema(
        name="list_files",
        description="List all Python files in the workspace.",
        properties={}
    ),

    # Tool 2: Read a file
    build_tool_schema(
        name="read_file",
        description="Read the contents of an existing Python file.",
        properties={
            "filename": string_param(
                "Name of the Python file to read"
            )
        }
    ),

    # Tool 3: Create a new file
    build_tool_schema(
        name="write_file",
        description=(
            "Create a new Python file. "
            "Do not use this tool to overwrite existing files."
        ),
        properties={
            "filename": string_param(
                "Name of the new Python file"
            ),
            "content": string_param(
                "Complete Python source code"
            )
        }
    ),

    # Tool 4: Search existing code
    build_tool_schema(
        name="search_code",
        description=(
            "Search Python files for functions, variables "
            "or specific code fragments."
        ),
        properties={
            "keyword": string_param(
                "Text to search for in the codebase"
            )
        }
    ),

    # Tool 5: Modify existing code
    build_tool_schema(
        name="edit_file",
        description=(
            "Modify an existing Python file by replacing "
            "an exact and unique block of code."
        ),
        properties={
            "filename": string_param(
                "Existing Python filename"
            ),
            "old_text": string_param(
                "Exact existing code to replace"
            ),
            "new_text": string_param(
                "Corrected or updated code"
            )
        }
    )


]



# ==================================================
# 3. EXECUTION AND TESTING TOOLS
# ==================================================

EXECUTION_TOOLS = [

    # Tool 6: Execute Python code
    build_tool_schema(
        name="run_python",
        description=(
            "Execute an existing Python script inside "
            "the restricted Docker environment. "
            "Return the output, errors and exit code."
        ),
        properties={
            "filename": string_param(
                "Name of the Python script to execute"
            )
        }
    ),

    # Tool 7: Run automated tests
    build_tool_schema(
        name="run_tests",
        description=(
            "Execute a Python unittest test file in Docker. "
            "Use the test results to identify failures "
            "and determine whether corrections are needed."
        ),
        properties={
            "filename": string_param(
                "Name of the existing unittest file"
            )
        }
    )
]


# ==================================================
# 4. FINAL TOOL REGISTRY FOR THE LLM
# ==================================================

TOOLS = FILES_TOOLS + EXECUTION_TOOLS
