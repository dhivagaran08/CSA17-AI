# agent.py

class Agent:
    """A customizable rule-based conversational agent."""
    def __init__(self, name):
        self.name = name
        self.rules = {}

    def add_rule(self, keyword, response):
        """Adds a rule to the agent's knowledge base."""
        self.rules[keyword.lower()] = response

    def get_response(self, message):
        """Generates a response based on the defined rules."""
        message = message.lower()
        for keyword, response in self.rules.items():
            if keyword in message:
                return response
        return self.rules.get("default", "I'm sorry, I don't understand. Can you please rephrase?")
