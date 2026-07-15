import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

try:
    from google import genai
    from google.genai import errors
except ImportError:
    print("Error: The 'google-genai' SDK is not installed.", file=sys.stderr)
    print("Please install the requirements using: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)

class AIChatbot:
    """
    A modular chatbot helper class that interfaces with the Google Gemini API.
    Handles client initialization, session-based memory, and basic error scenarios.
    """
    def __init__(self, model_name: str = "gemini-flash-lite-latest"):
        """
        Initializes the Gemini API client and starts a chat session.
        """
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API Key missing! Please ensure GEMINI_API_KEY is defined in your .env file."
            )
        
        # Initialize the GenAI Client.
        # It automatically loads GEMINI_API_KEY from environment, but we pass it explicitly for clarity.
        try:
            self.client = genai.Client(api_key=self.api_key)
        except Exception as e:
            raise RuntimeError(f"Failed to initialize Gemini GenAI client: {e}")
            
        self.model_name = model_name
        self.chat = None
        self.reset_session()

    def reset_session(self):
        """
        Resets the conversation history by creating a new chat session.
        """
        try:
            # client.chats.create initializes a stateful conversation session
            self.chat = self.client.chats.create(model=self.model_name)
        except Exception as e:
            raise RuntimeError(f"Failed to start a chat session with model '{self.model_name}': {e}")

    def send_prompt(self, user_input: str) -> str:
        """
        Sends a message to the active chat session and returns the AI's response.
        Handles API errors, network issues, and empty input validation.
        """
        clean_input = user_input.strip()
        if not clean_input:
            raise ValueError("Input prompt cannot be empty.")

        if not self.chat:
            raise RuntimeError("Chat session is not active. Call reset_session() first.")

        try:
            # Statefully send a message to Gemini. History is maintained automatically.
            response = self.chat.send_message(clean_input)
            
            if response and response.text:
                return response.text
            else:
                return "The model returned an empty response. Please try again."

        except errors.APIError as api_err:
            # Handles issues like invalid keys, quota limits, blocked content, or service outages.
            raise RuntimeError(f"Gemini API Error: {api_err.message} (Status Code: {api_err.code})")
        except Exception as net_err:
            # Handles connection drops, timeouts, DNS failures, etc.
            raise RuntimeError(f"Network or Connection Error: {net_err}")
