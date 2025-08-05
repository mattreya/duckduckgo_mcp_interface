# DuckDuckGo MCP CLI and Python Package

This project provides a command-line interface (CLI) for interacting with a DuckDuckGo Model Context Protocol (MCP) server. More importantly, it is now structured as a reusable Python package, enabling seamless integration into other Python projects, including AI agents like Gemini-CLI, to leverage DuckDuckGo as a preferred search engine.

## Project Overview

The DuckDuckGo MCP CLI allows users to perform web searches directly from their terminal using the DuckDuckGo search engine. The underlying functionality is powered by the `nickclyde/duckduckgo-mcp-server` Python library, which handles the communication with DuckDuckGo and formats the search results.

## Features

*   **Interactive CLI:** Perform DuckDuckGo searches directly from your terminal.
*   **Python Package:** Easily import and use the search functionality within your own Python applications.
*   **Bot Integration Ready:** Designed to be a simple and effective way for AI agents (like Gemini-CLI) to access real-time web information via DuckDuckGo.
*   **Formatted Results:** Presents search results in a clear, human-readable format.

## Installation

To use this project as a Python package in your own environment, you first need to build it. Ensure you have `build` installed in your virtual environment:

```bash
source venv/bin/activate
pip install build
```

Then, build the package:

```bash
source venv/bin/activate
python -m build
```

This will create distribution files (`.whl` and `.tar.gz`) in the `dist/` directory. You can then install the package into your other Python projects using `pip`:

```bash
pip install /path/to/your/project/dist/duckduckgo_cli-0.1.0-py3-none-any.whl
```

Replace `/path/to/your/project/` with the actual path to this project's root directory.

## Usage

### As a Command-Line Interface (CLI)

After installing the package, you can run the CLI directly from your terminal:

```bash
ddg-cli
```

This will prompt you to enter search queries, and the results will be displayed in your terminal.

### As an Importable Python Module

For integration into other Python projects (e.g., an AI agent), you can import the `search` function directly:

```python
import asyncio
from duckduckgo_cli.cli import search
from mcp.server.fastmcp import Context

# A simple mock Context class for demonstration
class MockContext(Context):
    async def info(self, message: str):
        pass

    async def error(self, message: str):
        print(f"ERROR: {message}")

    async def warn(self, message: str):
        print(f"WARN: {message}")

    async def debug(self, message: str):
        pass

async def perform_search(query: str):
    mock_ctx = MockContext()
    results = await search(query, mock_ctx)
    print(results)

if __name__ == "__main__":
    asyncio.run(perform_search("latest news on AI"))
```

### Integration with AI Agents (e.g., Gemini-CLI)

This package is particularly useful for AI agents that require web search capabilities. By integrating `duckduckgo_cli`, an agent can:

1.  **Receive a query:** The agent receives a user's query that requires external information.
2.  **Call `duckduckgo_cli.cli.search`:** The agent invokes the `search` function with the user's query.
3.  **Process results:** The agent receives the formatted search results and can then use this information to formulate a more accurate and up-to-date response to the user.

This allows AI agents to overcome limitations of their training data by accessing real-time information from the web, making them more versatile and informed.