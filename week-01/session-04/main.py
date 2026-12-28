from agent import run_agent
from tools import execution_tools as runtime


def main():
    print("Enter app requirement. Type END on a separate line:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "END":
            break
        lines.append(line)
    if not "\n".join(lines).strip():
        return
    try:
        print(run_agent("\n".join(lines)))
        if runtime.running and runtime.server_ready():
            print("Server responds at", runtime.URL, "| Review the app, then press ENTER to stop.")
            input()
        else:
            print("No working server confirmed. Inspect workspace and startup results.")
    except (EOFError, KeyboardInterrupt):
        print("Run interrupted.")
    except Exception as e:
        print("Agent error:", type(e).__name__)
    finally:
        if runtime.running:
            print(runtime.stop_application())


if __name__ == "__main__":
    main()
