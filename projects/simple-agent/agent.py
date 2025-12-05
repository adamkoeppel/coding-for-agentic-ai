"""
Simple AI Agent implementation.

This agent demonstrates the core concepts of how AI agents work:
1. Maintains a list of available tools
2. Can execute tools by name
3. Keeps track of actions taken
4. Handles errors gracefully
"""

from tools import TOOLS, list_tools


class SimpleAgent:
    """A basic AI agent that can use tools to accomplish tasks."""
    
    def __init__(self, name="Agent"):
        """
        Initialize the agent.
        
        Args:
            name: Name for the agent
        """
        self.name = name
        self.tools = TOOLS
        self.history = []  # Track all actions
        
    def use_tool(self, tool_name, **kwargs):
        """
        Execute a tool by name with given parameters.
        
        Args:
            tool_name: Name of the tool to use
            **kwargs: Parameters to pass to the tool
        
        Returns:
            Result from the tool
        """
        # Check if tool exists
        if tool_name not in self.tools:
            error_msg = f"Tool '{tool_name}' not found. Available tools: {list(self.tools.keys())}"
            self._log_action(tool_name, kwargs, {"error": error_msg})
            return {"error": error_msg}
        
        # Get the tool function
        tool = self.tools[tool_name]
        
        # Execute the tool
        try:
            result = tool(**kwargs)
            self._log_action(tool_name, kwargs, result)
            return result
        except Exception as e:
            error_result = {"error": f"Tool execution failed: {str(e)}"}
            self._log_action(tool_name, kwargs, error_result)
            return error_result
    
    def _log_action(self, tool_name, params, result):
        """Log an action to history."""
        self.history.append({
            "tool": tool_name,
            "params": params,
            "result": result
        })
    
    def show_history(self):
        """Display the agent's action history."""
        print(f"\n=== {self.name}'s Action History ===")
        if not self.history:
            print("No actions taken yet.")
            return
        
        for i, action in enumerate(self.history, 1):
            print(f"\n{i}. Tool: {action['tool']}")
            print(f"   Params: {action['params']}")
            
            # Display result preview
            result = action['result']
            if isinstance(result, list):
                print(f"   Result: {len(result)} items")
            elif isinstance(result, dict) and len(str(result)) > 100:
                print(f"   Result: {str(result)[:100]}...")
            else:
                print(f"   Result: {result}")
    
    def clear_history(self):
        """Clear the action history."""
        self.history = []
        print("History cleared.")
    
    def list_available_tools(self):
        """Show all available tools."""
        print(f"\n=== {self.name}'s Available Tools ===")
        tools = list_tools()
        for name, info in tools.items():
            print(f"- {name}: {info['description']}")
    
    def run_task(self, task_steps):
        """
        Run a sequence of tasks.
        
        Args:
            task_steps: List of dictionaries with 'tool' and 'params' keys
        
        Returns:
            List of results
        """
        print(f"\n=== {self.name} Starting Task ===")
        results = []
        
        for i, step in enumerate(task_steps, 1):
            tool_name = step['tool']
            params = step.get('params', {})
            
            print(f"\nStep {i}: Using {tool_name}")
            result = self.use_tool(tool_name, **params)
            results.append(result)
            
            # Check for errors
            if isinstance(result, dict) and 'error' in result:
                print(f"❌ Error: {result['error']}")
                print("Task stopped due to error.")
                break
            else:
                print("✓ Success")
        
        print(f"\n=== Task Complete ===")
        return results


# Example usage
if __name__ == "__main__":
    # Create an agent
    agent = SimpleAgent(name="CodeBot")
    
    # Show available tools
    agent.list_available_tools()
    
    # Use some tools
    print("\n=== Testing Tools ===")
    
    # Get current time
    time = agent.use_tool("get_current_time")
    print(f"\nCurrent time: {time.get('formatted')}")
    
    # Do a calculation
    calc = agent.use_tool("calculate", operation="multiply", a=7, b=6)
    print(f"\n7 × 6 = {calc.get('result')}")
    
    # Search GitHub
    repos = agent.use_tool("search_github", query="python tutorial", max_results=3)
    if isinstance(repos, list):
        print(f"\nFound {len(repos)} Python tutorial repos:")
        for repo in repos:
            print(f"- {repo['name']} (⭐ {repo['stars']})")
    
    # Show history
    agent.show_history()
