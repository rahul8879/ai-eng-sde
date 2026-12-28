import subprocess
import uuid
import time
import http.client
import hashlib
from tools.file_tools import WORKSPACE, safe_path

IMAGE = "class-app-builder:session3"
URL = "http://127.0.0.1:8000"

APP = "class-app-" + uuid.uuid4().hex[:10]
VOLUME = "class-app-data-" + hashlib.sha256(str(WORKSPACE.resolve()).encode()).hexdigest()[:12]
running = False

def docker(args):
    try:
        p = subprocess.run(["docker", *args], capture_output=True, text=True, timeout=30)
        return {"returncode": p.returncode, "stdout": p.stdout[-4000:], "stderr": p.stderr[-4000:]}
    except (OSError, subprocess.TimeoutExpired) as e:
        return {"returncode": -1, "stderr": str(e)}
    

def flags():
    return ["--pull", "never", "--read-only", "--memory", "256m", "--cpus", "1",
            "--pids-limit", "128", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--tmpfs", "/tmp:rw,nosuid,nodev,size=32m,mode=1777",
            "-v", f"{WORKSPACE.resolve()}:/workspace:ro", "-w", "/workspace"]




def run_python(filename):
    if not filename.endswith(".py") or not safe_path(filename).is_file():
        raise ValueError("Python file not found")
    name = "class-run-" + uuid.uuid4().hex[:8]
    try:
        return docker(["run", "--rm", "--name", name, "--network", "none",
                       *flags(), "--tmpfs", "/data:rw,size=32m,mode=1777",
                       IMAGE, "python", filename])
    finally:
        docker(["rm", "-f", name])



# new tools
def server_ready():
    conn = http.client.HTTPConnection("127.0.0.1", 8000, timeout=1)
    try:
        conn.request("GET", "/health")
        return conn.getresponse().status == 200
    except (OSError, http.client.HTTPException):
        return False
    finally:
        conn.close()


def start_application():
    global running
    if running:
        return {"error": "Stop current application before restarting"}
    if not safe_path("backend/main.py").is_file():
        return {"error": "Generate backend/main.py first"}
    result = docker(["run", "-d", "--name", APP, *flags(),
                     "-p", "127.0.0.1:8000:8000", "-v", f"{VOLUME}:/data",
                     IMAGE, "python", "-m", "uvicorn", "backend.main:app",
                     "--host", "0.0.0.0", "--port", "8000"])
    if result["returncode"] != 0:
        docker(["rm", "-f", APP])
        return result
    running = True
    # Wait for startup, not just a container ID.
    for _ in range(20):
        if server_ready():
            return {"status": "started", "url": URL}
        time.sleep(0.5)
    logs = docker(["logs", "--tail", "25", APP])
    stop_application()
    return {"error": "Server did not start", "logs": logs}



def stop_application():
    global running
    if running:
        result = docker(["rm", "-f", APP])
        if result["returncode"] != 0 and "No such container" not in result["stderr"]:
            return result
    running = False
    return {"status": "stopped"}
