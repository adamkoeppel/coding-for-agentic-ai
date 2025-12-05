"""
Main demo file - shows how to use the Simple Agent.

Run this file to see the agent in action!
"""

from agent import SimpleAgent


def demo_basic_usage():
    """Demonstrate basic agent usage."""
    print("=" * 60)
    print("DEMO 1: Basic Agent Usage")
    print("=" * 60)
    
    agent = SimpleAgent(name="DemoBot")
    
    # List available tools
    agent.list_available_tools()
    
    # Use different tools
    print("\n--- Getting current time ---")
    time = agent.use_tool("get_current_time")
    print(f"Today is {time['formatted']}")
    
    print("\n--- Doing math ---")
    result = agent.use_tool("calculate", operation="add", a=42, b=8)
    print(f"42 + 8 = {result['result']}")
    
    print("\n--- Getting a joke ---")
    joke = agent.use_tool("get_random_joke")
    if 'full' in joke:
        print(joke['full'])


def demo_github_search():
    """Demonstrate GitHub search capabilities."""
    print("\n" + "=" * 60)
    print("DEMO 2: GitHub Repository Search")
    print("=" * 60)
    
    agent = SimpleAgent(name="SearchBot")
    
    # Search for Python AI repos
    print("\n--- Searching for 'python machine learning' ---")
    repos = agent.use_tool("search_github", query="python machine learning", max_results=5)
    
    if isinstance(repos, list):
        print(f"\nTop {len(repos)} repositories:")
        for i, repo in enumerate(repos, 1):
            print(f"\n{i}. {repo['name']}")
            print(f"   ⭐ Stars: {repo['stars']}")
            print(f"   📝 {repo['description'][:100] if repo['description'] else 'No description'}...")


def demo_file_operations():
    """Demonstrate file reading and writing."""
    print("\n" + "=" * 60)
    print("DEMO 3: File Operations")
    print("=" * 60)
    
    agent = SimpleAgent(name="FileBot")
    
    # Write a file
    print("\n--- Writing to a file ---")
    content = """Hello! This is a test file created by the agent.

This demonstrates how agents can:
- Read files
- Write files
- Process data

Pretty cool, right?"""
    
    result = agent.use_tool("write_file", filename="agent_output.txt", content=content)
    if result.get('success'):
        print("✓ File written successfully!")
    
    # Read the file back
    print("\n--- Reading the file back ---")
    file_content = agent.use_tool("read_file", filename="agent_output.txt")
    if 'content' in file_content:
        print("File contents:")
        print("-" * 40)
        print(file_content['content'])
        print("-" * 40)


def demo_task_sequence():
    """Demonstrate running a sequence of tasks."""
    print("\n" + "=" * 60)
    print("DEMO 4: Task Sequence")
    print("=" * 60)
    
    agent = SimpleAgent(name="TaskBot")
    
    # Define a sequence of tasks
    tasks = [
        {
            "tool": "get_current_time",
            "params": {}
        },
        {
            "tool": "calculate",
            "params": {"operation": "multiply", "a": 12, "b": 12}
        },
        {
            "tool": "search_github",
            "params": {"query": "python beginner", "max_results": 2}
        }
    ]
    
    # Run the task sequence
    results = agent.run_task(tasks)
    
    # Show what happened
    agent.show_history()


def demo_error_handling():
    """Demonstrate how the agent handles errors."""
    print("\n" + "=" * 60)
    print("DEMO 5: Error Handling")
    print("=" * 60)
    
    agent = SimpleAgent(name="ErrorBot")
    
    # Try to use a tool that doesn't exist
    print("\n--- Trying to use non-existent tool ---")
    result = agent.use_tool("nonexistent_tool")
    print(f"Result: {result}")
    
    # Try to read a file that doesn't exist
    print("\n--- Trying to read non-existent file ---")
    result = agent.use_tool("read_file", filename="doesnt_exist.txt")
    print(f"Result: {result}")
    
    # The agent continues working even after errors!
    print("\n--- Agent can still work after errors ---")
    joke = agent.use_tool("get_random_joke")
    if 'full' in joke:
        print(f"Joke: {joke['full']}")


def main():
    """Run all demos."""
    print("\n" + "=" * 60)
    print("SIMPLE AI AGENT DEMONSTRATION")
    print("=" * 60)
    print("\nThis demonstrates how AI agents work using tools!")
    print("Press Enter to continue through each demo...")
    input()
    
    # Run each demo
    demo_basic_usage()
    input("\nPress Enter for next demo...")
    
    demo_github_search()
    input("\nPress Enter for next demo...")
    
    demo_file_operations()
    input("\nPress Enter for next demo...")
    
    demo_task_sequence()
    input("\nPress Enter for next demo...")
    
    demo_error_handling()
    
    print("\n" + "=" * 60)
    print("DEMOS COMPLETE!")
    print("=" * 60)
    print("\nNow you understand how AI agents work with tools!")
    print("Try modifying the code to add your own tools and tasks.")
    print("\n💡 Tip: Real AI agents like ChatGPT work the same way,")
    print("   but use an AI model to decide which tools to use!")


if __name__ == "__main__":
    main()
