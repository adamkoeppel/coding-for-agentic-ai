"""
Tools that the agent can use to accomplish tasks.

Each tool is a function that:
1. Takes specific parameters
2. Performs an action
3. Returns a result
"""

import requests
import json
from datetime import datetime


def search_github(query, max_results=5):
    """
    Search GitHub repositories.
    
    Args:
        query: Search term
        max_results: Maximum number of results to return
    
    Returns:
        List of repository information
    """
    try:
        url = "https://api.github.com/search/repositories"
        params = {
            "q": query,
            "sort": "stars",
            "order": "desc"
        }
        
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            repos = data['items'][:max_results]
            
            results = []
            for repo in repos:
                results.append({
                    "name": repo['full_name'],
                    "stars": repo['stargazers_count'],
                    "description": repo['description'],
                    "url": repo['html_url']
                })
            return results
        else:
            return {"error": f"GitHub API error: {response.status_code}"}
            
    except Exception as e:
        return {"error": str(e)}


def get_current_time():
    """
    Get the current date and time.
    
    Returns:
        Dictionary with current time information
    """
    now = datetime.now()
    return {
        "time": now.strftime("%H:%M:%S"),
        "date": now.strftime("%Y-%m-%d"),
        "day": now.strftime("%A"),
        "formatted": now.strftime("%B %d, %Y at %I:%M %p")
    }


def calculate(operation, a, b):
    """
    Perform a mathematical calculation.
    
    Args:
        operation: One of 'add', 'subtract', 'multiply', 'divide'
        a: First number
        b: Second number
    
    Returns:
        Result of the calculation
    """
    operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else "Cannot divide by zero"
    }
    
    if operation not in operations:
        return {"error": f"Unknown operation: {operation}"}
    
    try:
        result = operations[operation](a, b)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}


def get_random_joke():
    """
    Fetch a random joke from an API.
    
    Returns:
        A joke with setup and punchline
    """
    try:
        response = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=5
        )
        
        if response.status_code == 200:
            joke = response.json()
            return {
                "setup": joke['setup'],
                "punchline": joke['punchline'],
                "full": f"{joke['setup']} - {joke['punchline']}"
            }
        else:
            return {"error": "Could not fetch joke"}
            
    except Exception as e:
        return {"error": str(e)}


def write_file(filename, content):
    """
    Write content to a file.
    
    Args:
        filename: Name of the file
        content: Content to write
    
    Returns:
        Success or error message
    """
    try:
        with open(filename, 'w') as f:
            f.write(content)
        return {"success": True, "message": f"Written to {filename}"}
    except Exception as e:
        return {"error": str(e)}


def read_file(filename):
    """
    Read content from a file.
    
    Args:
        filename: Name of the file
    
    Returns:
        File content or error message
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
        return {"content": content}
    except FileNotFoundError:
        return {"error": f"File not found: {filename}"}
    except Exception as e:
        return {"error": str(e)}


# Tool registry - maps tool names to functions
TOOLS = {
    "search_github": search_github,
    "get_current_time": get_current_time,
    "calculate": calculate,
    "get_random_joke": get_random_joke,
    "write_file": write_file,
    "read_file": read_file
}


def list_tools():
    """Get information about all available tools."""
    tool_info = {}
    for name, func in TOOLS.items():
        tool_info[name] = {
            "name": name,
            "description": func.__doc__.strip().split('\n')[0]
        }
    return tool_info
