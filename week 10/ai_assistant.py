# File: ai_assistant.py
# Purpose: Wraps the AI model for contextual analysis.

import os
from typing import List, Dict

# Assuming the use of a library for the AI client (e.g., google-genai)
# from google import genai 

class AIAssistant:
    """Handles contextual interaction with the AI model."""
    
    # Placeholder for the API Client - assumes initialization with key
    def __init__(self, system_prompt: str = "You are a helpful analyst."):
        self._system_prompt = system_prompt
        self._history: List[Dict[str, str]] = []
        
        # NOTE: In a real project, you would initialize the Gemini client here 
        # using os.environ.get("GEMINI_API_KEY")

    def set_system_prompt(self, context_data: str) -> None:
        """
        Sets the AI's system prompt with live, summarized dashboard data.
        This provides the *context* for analysis (e.g., "There are 15 open incidents...").
        """
        self._system_prompt = (
            "You are a specialized intelligence platform assistant. "
            "Analyze the data provided below and answer user questions only based on this information. "
            f"CURRENT DATA CONTEXT: {context_data}"
        )

    def send_message(self, user_message: str) -> str:
        """
        Sends the user message along with the system context to the AI model.
        """
        self._history.append({"role": "user", "content": user_message})

        # --- Placeholder for the actual API Call (Gemini) ---
        
        # In a real environment, the API call would use self._system_prompt
        # and the user message to generate a content response.
        
        # Fake Response to demonstrate functionality:
        if "incident" in user_message.lower():
             response = f"AI analyzing based on current context: '{self._system_prompt[140:200]}...'"
        else:
             response = "AI: I'm ready to analyze your incident data."
        
        # --- End Placeholder ---
        
        self._history.append({"role": "assistant", "content": response})
        return response

    def get_history(self) -> List[Dict[str, str]]:
        return self._history