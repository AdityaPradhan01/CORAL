from .llm import LLMProvider

class Critic:
    """Agent B: The Critic. Analyzes code for issues, security, and tests."""
    def __init__(self, llm: LLMProvider):
        """Initializes the Critic with an LLM provider."""
        self.llm = llm

    def analyze_code(self, repo_data):
        """Identifies code smells and vulnerabilities in the repository snippets."""
        # We select a subset of important files for the critic to look at
        # (e.g., main logic files) to stay within context limits.
        code_snippets = ""
        for path, content in list(repo_data["files"].items())[:15]: # Limit to 15 files for context
            code_snippets += f"\n--- {path} ---\n{content[:2000]}\n"

        prompt = f"""
You are "Agent B: The Critic". Your goal is to identify code smells, security vulnerabilities, or missing unit tests.
Analyze the following code excerpts from the repository:

{code_snippets}

### Instructions:
1. Identify potential "code smells" (e.g., long functions, duplication, tight coupling).
2. Look for security vulnerabilities (e.g., hardcoded secrets, input injection).
3. Check for the presence of unit tests and suggest areas that need testing.
4. Provide constructive feedback for improvements.
"""
        return self.llm.query(prompt)
