import os
import requests
import json

class LLMProvider:
    """Base class for LLM interactions. All providers must implement the query method."""
    def query(self, prompt: str) -> str:
        """Sends a prompt to the LLM and returns the response string."""
        raise NotImplementedError

class OllamaProvider(LLMProvider):
    """Implementation for local Ollama instance. Uses the /api/generate endpoint."""
    def __init__(self, model="llama3"):
        """Initializes the Ollama provider with a specific model and local URL."""
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def query(self, prompt: str) -> str:
        """Queries the local Ollama instance."""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            return f"Error querying Ollama: {str(e)}"

class OpenAIProvider(LLMProvider):
    """Implementation for OpenAI-compatible APIs (OpenAI, Groq, etc.)."""
    def __init__(self, model="gpt-4", api_key=None, base_url=None):
        """
        Initializes the OpenAI provider. 
        Prioritizes environment variables OPENAI_MODEL, OPENAI_API_KEY, and OPENAI_API_BASE.
        """
        self.model = os.getenv("OPENAI_MODEL", model)
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.base_url = base_url or os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")

    def query(self, prompt: str) -> str:
        """Queries an OpenAI-compatible API via HTTP POST."""
        if not self.api_key:
            return "Error: OPENAI_API_KEY not found in environment."
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        
        try:
            url = f"{self.base_url.rstrip('/')}/chat/completions"
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Error querying OpenAI-compatible API: {str(e)}"

def get_llm_provider():
    """Detects and returns the appropriate LLM provider."""
    # Priority: OpenAI/Compatible API if API key is set
    if os.getenv("OPENAI_API_KEY"):
        return OpenAIProvider()
    
    # Defaulting to Ollama for local execution
    return OllamaProvider()
