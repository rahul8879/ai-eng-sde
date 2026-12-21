from agent import run_agent


if __name__ == "__main__":

    # Take requirement from user
    user_query = input("Enter your requirement: ")

    # Execute the AI agent
    result = run_agent(user_query)

    print("\nFinal Response:")
    print(result)