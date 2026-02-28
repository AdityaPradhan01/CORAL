from .llm import LLMProvider

class Architect:
    """Agent A: The Architect. Responsible for mapping repository structure and dependencies."""
    def __init__(self, llm: LLMProvider):
        """Initializes the Architect with an LLM provider."""
        self.llm = llm

    def map_repository(self, repo_data):
        """Analyzes repository data to map architecture and dependencies."""
        structure = "\n".join(repo_data["structure"])
        # Extract package files for deep dependency understanding
        config_files = {k: v for k, v in repo_data["files"].items() if k in ['package.json', 'requirements.txt', 'go.mod', 'pyproject.toml']}
        config_summary = "\n".join([f"--- {k} ---\n{v}" for k, v in config_files.items()])

        prompt = f"""
You are "Agent A: The Architect". Your goal is to map out the repository structure and dependencies.
Based on the file list and configuration contents below, provide a high-level overview of the project architecture.

### Directory Structure:
{structure}

### Configuration Files:
{config_summary}

### Instructions:
1. Identify the main programming languages used.
2. Describe the overall architecture (e.g., MVC, Microservices, Monolith, CLI tool).
3. Identify the core dependencies and their purpose.
4. Briefly explain the purpose of the main folders.
"""
        return self.llm.query(prompt)
