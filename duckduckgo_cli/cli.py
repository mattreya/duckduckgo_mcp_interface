import asyncio
from duckduckgo_mcp_server.server import DuckDuckGoSearcher
from mcp.server.fastmcp import Context # Import Context

# Mock Context class for our simple client
class MockContext(Context):
    async def info(self, message: str):
        # print(f"INFO: {message}") # Uncomment for verbose logging
        pass

    async def error(self, message: str):
        print(f"ERROR: {message}")

    async def warn(self, message: str):
        print(f"WARN: {message}")

    async def debug(self, message: str):
        # print(f"DEBUG: {message}") # Uncomment for verbose logging
        pass

async def main():
    """
    Main function to run the terminal interface.
    """
    searcher = DuckDuckGoSearcher()
    mock_ctx = MockContext()

    while True:
        query = input("Enter your search query (or 'quit' to exit): ")
        if query.lower() == 'quit':
            break

        print(f"Searching for: {query}")
        # Call the search method directly on the searcher instance
        results = await searcher.search(query, mock_ctx)

        if results:
            print("\n--- Search Results ---")
            # Format the results using the searcher's method
            print(searcher.format_results_for_llm(results))
        else:
            print("No results found or an error occurred.")

if __name__ == "__main__":
    asyncio.run(main())
