# Main application file for the AI agent builder
from agent import Agent

def main():
    """Main function for the AI agent builder app."""
    print("Welcome to the AI Agent Builder App!")
    print("Let's create a new conversational agent.")

    # Get the agent's name
    agent_name = input("What would you like to name your agent? ")
    agent = Agent(agent_name)

    # Add rules to the agent
    print(f"\nNow, let's add some rules for {agent.name}.")
    print("Enter a keyword and the response your agent should give.")
    print("You can also add a 'default' keyword for a catch-all response.")
    while True:
        keyword = input("Enter a keyword (or 'done' to finish): ")
        if keyword.lower() == 'done':
            break
        response = input(f"Enter the response for '{keyword}': ")
        agent.add_rule(keyword, response)

    print(f"\n{agent.name} has been created successfully!")
    print(f"You can now chat with {agent.name}. Type 'quit' to exit.")

    # Chat with the agent
    while True:
        message = input("You: ")
        if message.lower() == 'quit':
            break
        response = agent.get_response(message)
        print(f"{agent.name}: {response}")

if __name__ == "__main__":
    main()
