# My First AI Agent

A collection of AI agents built with the [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/), exploring multi-tool agents and browser automation.

## Agents

### `my_agent`
A starter AI agent built with Google ADK — the foundation for experimenting with agent-based AI workflows.

### `multi_tool_agent`
An agent equipped with multiple tools, demonstrating how to give an AI agent access to different capabilities and let it decide which to use.

### `browser_agent`
An agent that can interact with the web browser, enabling tasks like web search, page navigation, and extracting information from websites.

## Getting Started

### Prerequisites
- Python 3.10+
- [Google ADK](https://google.github.io/adk-docs/)

### Installation

```bash
# Clone the repository
git clone https://github.com/sdxo1996/my-first-AI-Agent.git
cd my-first-AI-Agent

# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install google-adk
```

### Configuration

Each agent folder has a `.env` file for API keys. Copy and fill in your credentials:

```bash
cp my_agent/.env.example my_agent/.env
```

### Running an Agent

```bash
adk run my_agent
```

Or launch the ADK web UI:

```bash
adk web
```

## Project Structure

```
├── my_agent/           # Starter agent
├── multi_tool_agent/   # Agent with multiple tools
├── browser_agent/      # Browser automation agent
└── .gitignore
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
