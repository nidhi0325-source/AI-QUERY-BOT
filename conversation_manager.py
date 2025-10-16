# conversation_manager.py
class ConversationManager:
    def __init__(self):
        self.conversation_history = []

    def add_message(self, role, content):
        """Add a message to the conversation."""
        self.conversation_history.append({"role": role, "content": content})

    def get_conversation(self):
        """Return full conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Reset the conversation."""
        self.conversation_history = []
