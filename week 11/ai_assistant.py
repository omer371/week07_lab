from typing import List, Dict

class AIAssistant:
    """
    Simple wrapper around an AI/chat model.
    """
    def __init__(self, system_prompt: str = "You are a helpful analyst.", api_client=None):
        self._system_prompt = system_prompt
        self._history: List[Dict[str, str]] = []
        self._api_client = api_client 

    def set_system_prompt(self, prompt: str) -> None:
        """Dynamically updates the AI's core instruction/context."""
        self._system_prompt = prompt
        
    def send_message(self, user_message: str) -> str:
        """
        Sends a message to the AI and gets a response.
        (The body below is a placeholder for your actual API call.)
        """
        self._history.append({"role": "user", "content": user_message})

        # Fake response for the structural workshop:
        print(f"AI using context: {self._system_prompt}")
        response = f"[AI Assistant Reply]: Analyzing data based on context. Query was: '{user_message}'"
        
        self._history.append({"role": "assistant", "content": response})
        return response

    def clear_history(self) -> None:
        """Resets the chat history."""
        self._history.clear()
        
    def get_history(self) -> List[Dict[str, str]]:
        """Returns the current chat history."""
        return self._history