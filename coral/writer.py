from .llm import LLMProvider

class Writer:
    """Agent C: The Writer. Synthesizes reports into a final README document."""
    def __init__(self, llm: LLMProvider):
        """Initializes the Writer with an LLM provider."""
        self.llm = llm

    def generate_readme(self, architect_report, critic_report):
        """Generates a professional README based on agent findings."""
        prompt = f"""
You are "Agent C: The Writer". Your goal is to generate a comprehensive README.md or "Getting Started" guide for the repository.
You have been provided with reports from the Architect (mapping the structure) and the Critic (identifying issues/tests).

### Architect's Report:
{architect_report}

### Critic's Report:
{critic_report}

### Instructions:
1. Create a professional README.md.
2. Include sections like: Project Title, Overview, Project Structure, Core Dependencies, and Getting Started.
3. Don't mention that you are an AI or Agent C. Write it as a lead maintainer of the project.
4. Use clear markdown formatting.
"""
        return self.llm.query(prompt)
