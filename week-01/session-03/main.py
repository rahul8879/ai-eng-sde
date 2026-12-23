from agent import run_agent


def main():

    print("=" * 50)
    print("AI CODING AGENT")
    print("=" * 50)

    print("\nEnter your requirements.")
    print("Type END on a separate line when finished.\n")

    # Collect multiple lines of user requirements
    lines = []

    while True:

        line = input()

        # Stop collecting input
        if line.strip() == "END":
            break

        lines.append(line)

    # Combine all lines into one requirement
    requirement = "\n".join(lines).strip()

    if not requirement:
        print("Please provide a requirement.")
        return

    # Start the agent
    result = run_agent(requirement)

    print("\n" + "=" * 50)
    print("FINAL RESPONSE")
    print("=" * 50)
    print(result)


if __name__ == "__main__":
    main()