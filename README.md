# 🪸 Coral: Automated Repository Auditor

Coral is a multi-agent system designed to audit local repositories. It uses a team of specialized AI agents to crawl your codebase, map its architecture, identify potential issues, and generate comprehensive documentation.

## 🚀 Features

- **Multi-Agent Architecture**: 
  - **The Architect**: Maps directory structure and dependency trees.
  - **The Critic**: Identifies code smells, security vulnerabilities, and missing tests.
  - **The Writer**: Synthesizes agent reports into professional documentation.
- **Flexible LLM Support**: Works with local **Ollama** instances or any **OpenAI-compatible API** (OpenAI, Groq, etc.).
- **Local First**: Audits your local directories without needing to push to a remote server.

## 🛠️ Getting Started

### Prerequisites

- Python 3.8+
- [Ollama](https://ollama.com/) (for local execution) or an OpenAI API Key.

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/coral.git
   cd coral
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Configuration

Coral automatically detects your LLM provider based on environment variables.

#### Option 1: Using Ollama (Local)
Ensure Ollama is running and has the `llama3` model pulled:
```bash
ollama pull llama3
```
Running Coral without an `OPENAI_API_KEY` will default to Ollama.

#### Option 2: Using OpenAI or Compatible APIs
Set your API key and (optionally) the base URL and model:
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY = "your-api-key"
$env:OPENAI_API_BASE = "https://api.openai.com/v1" # Optional
$env:OPENAI_MODEL = "gpt-4" # Optional

# Linux/macOS
export OPENAI_API_KEY="your-api-key"
```

### Usage

Run the auditor on any local directory:
```bash
python main.py /path/to/your/repo
```

By default, the output is saved to `CORAL_README.md`. You can specify a custom output path:
```bash
python main.py /path/to/repo --output MY_AUDIT.md
```

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
