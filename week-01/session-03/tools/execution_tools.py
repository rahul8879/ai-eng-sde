import subprocess
import uuid
from .file_tools import WORKSPACE, safe_path


# ==================================================
# 1. EXECUTION CONFIGURATION
# ==================================================

DOCKER_IMAGE = "python:3.12-slim"
EXECUTION_TIMEOUT = 20

# ==================================================
# 2. COMMON EXECUTION ENGINE
# ==================================================



def execute_python(arguments):
    """
    Internal helper for executing Python inside Docker.

    This function is NOT directly exposed to the LLM.
    """

    container_name = f"coding-agent-{uuid.uuid4().hex}"

    command = [
        "docker", "run",
        "--rm",
        "--name", container_name,
        "--pull", "never",

        # Security and resource restrictions
        "--network", "none",
        "--memory", "128m",
        "--cpus", "0.5",
        "--pids-limit", "64",
        "--read-only",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--user", "65534:65534",

        # Make the generated code available in Docker
        "-v", f"{WORKSPACE.resolve()}:/workspace:ro",

        # Set the container working directory
        "-w", "/workspace",

        # Execute the requested Python operation
        DOCKER_IMAGE,
        "python", "-B",
        *arguments
    ]

    try:

        # Start the container and capture its output
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT
        )

        # Return execution feedback to the caller
        return {
            "returncode": result.returncode,
            "stdout": result.stdout[-8000:],
            "stderr": result.stderr[-8000:]
        }

    except subprocess.TimeoutExpired:
        return {"error": "Execution timed out"}

    except OSError as error:
        return {"error": str(error)}

    finally:

        # Attempt cleanup, including after a timeout
        try:
            subprocess.run(
                ["docker", "rm", "-f", container_name],
                capture_output=True,
                timeout=10
            )
        except (OSError, subprocess.TimeoutExpired):
            pass



# ==================================================
# 3. PUBLIC TOOL: EXECUTE PYTHON FILE
# ==================================================

def run_python(filename):
    """Execute a generated Python script."""

    path = safe_path(filename)

    if not path.is_file():
        return {"error": "File not found"}

    return execute_python([filename])

# print(run_python('test.py'))


def run_tests(filename):
    """Execute a Python unittest test file."""

    path = safe_path(filename)

    if not path.is_file():
        return {"error": "Test file not found"}

    return execute_python([
        "-m", "unittest", "-v", filename
    ])



