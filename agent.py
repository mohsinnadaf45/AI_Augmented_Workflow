"""
Simple AI Agent
A rule-based conversational agent used as the starting point for the
AI-Augmented Workflow assignment.

As you use GitHub Copilot to extend this file, record every accepted
suggestion in Contribution_Log.md (see the template in that file).
"""


def get_response(user_input: str) -> str:
    """Return the agent's response to a single line of user input."""
    text = user_input.lower().strip()

    if text in ("bye", "exit", "quit"):
        return "Agent: Goodbye!"
    elif "hello" in text or "hi" in text:
        return "Agent: Hello! Nice to meet you."
    elif "name" in text:
        return "Agent: I am a simple AI agent."
    elif "help" in text:
        return "Agent: Try saying hello, asking my name, or typing 'bye' to exit."
    else:
        return "Agent: Sorry, I don't understand."


def chatbot():
    print("Simple AI Agent (type 'bye' to exit)")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(response)
        if response == "Agent: Goodbye!":
            break


if __name__ == "__main__":
    chatbot()
