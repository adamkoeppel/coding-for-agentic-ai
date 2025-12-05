# Lesson 5: APIs and HTTP

## What is an API?

API stands for "Application Programming Interface." It's a way for programs to talk to each other over the internet!

Think of it like a restaurant:
- You (the program) look at the menu (API documentation)
- You order food (make a request)
- The kitchen (server) prepares it
- The waiter (API) brings you the food (response)

## HTTP Basics

HTTP is the language programs use to communicate over the web. There are different types of requests:

- **GET** - Retrieve data (like viewing a webpage)
- **POST** - Send data to create something new
- **PUT** - Update existing data
- **DELETE** - Remove data

## Making Your First API Request

```python
import requests

# Make a GET request
response = requests.get("https://api.github.com")

# Check if request was successful
if response.status_code == 200:
    print("Success!")
    data = response.json()  # Convert JSON response to Python dict
    print(data)
else:
    print(f"Error: {response.status_code}")
```

## Working with JSON Data

APIs usually send data in JSON format:

```python
import requests

# Get information about a GitHub user
response = requests.get("https://api.github.com/users/octocat")

if response.status_code == 200:
    user_data = response.json()
    
    print(f"Username: {user_data['login']}")
    print(f"Name: {user_data['name']}")
    print(f"Public repos: {user_data['public_repos']}")
```

## Sending Data with POST

```python
import requests

# Example: Send data to an API
url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "title": "My First API Post",
    "body": "This is the content of my post!",
    "userId": 1
}

response = requests.post(url, json=new_post)

if response.status_code == 201:  # 201 means "Created"
    print("Post created successfully!")
    print(response.json())
```

## Query Parameters

Add extra information to your requests:

```python
import requests

# Search for repositories
url = "https://api.github.com/search/repositories"

params = {
    "q": "python",  # Search for Python repos
    "sort": "stars",  # Sort by stars
    "order": "desc"   # Descending order
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    repos = data['items'][:5]  # Get top 5
    
    for repo in repos:
        print(f"{repo['name']} - ⭐ {repo['stargazers_count']}")
```

## Headers and Authentication

Some APIs require authentication:

```python
import requests

# Example with headers
headers = {
    "User-Agent": "MyApp/1.0",
    "Accept": "application/json"
}

response = requests.get("https://api.github.com", headers=headers)

# Example with API key (don't share your real keys!)
# api_key = "your-secret-key-here"
# headers = {"Authorization": f"Bearer {api_key}"}
```

## Error Handling

Always handle potential errors:

```python
import requests

def fetch_user_data(username):
    """Safely fetch GitHub user data"""
    try:
        url = f"https://api.github.com/users/{username}"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print("User not found!")
            return None
        else:
            print(f"Error: {response.status_code}")
            return None
            
    except requests.exceptions.Timeout:
        print("Request timed out!")
        return None
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

# Use it
user = fetch_user_data("octocat")
if user:
    print(f"Found user: {user['login']}")
```

## Practical Example: Weather App

```python
import requests

def get_weather(city):
    """
    Get weather for a city using a free weather API
    Note: You'd need to sign up for a real API key
    """
    # This is a demo - real APIs need keys
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": "YOUR_API_KEY",  # Get free key from openweathermap.org
        "units": "metric"  # Celsius
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            temp = data['main']['temp']
            description = data['weather'][0]['description']
            
            print(f"Weather in {city}:")
            print(f"Temperature: {temp}°C")
            print(f"Conditions: {description}")
        else:
            print(f"Could not fetch weather: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {e}")

# Use it (with a real API key)
# get_weather("London")
```

## Practical Example: Simple AI Agent Tool

Here's how an AI agent might use APIs:

```python
import requests

class SimpleAgent:
    """A basic AI agent that can use tools (APIs)"""
    
    def __init__(self):
        self.tools = {
            "search_github": self.search_github,
            "get_weather": self.get_weather,
            "get_joke": self.get_joke
        }
    
    def search_github(self, query):
        """Tool: Search GitHub repositories"""
        url = "https://api.github.com/search/repositories"
        params = {"q": query, "sort": "stars", "order": "desc"}
        
        response = requests.get(url, params=params)
        if response.status_code == 200:
            repos = response.json()['items'][:3]
            return [r['full_name'] for r in repos]
        return []
    
    def get_joke(self):
        """Tool: Get a random joke"""
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        if response.status_code == 200:
            joke = response.json()
            return f"{joke['setup']} - {joke['punchline']}"
        return "No joke found!"
    
    def use_tool(self, tool_name, *args):
        """Use a specific tool"""
        if tool_name in self.tools:
            return self.tools[tool_name](*args)
        return "Tool not found!"

# Use the agent
agent = SimpleAgent()

print("=== Using search_github tool ===")
repos = agent.use_tool("search_github", "python machine learning")
for repo in repos:
    print(f"- {repo}")

print("\n=== Using get_joke tool ===")
joke = agent.use_tool("get_joke")
print(joke)
```

## Practice Exercises

Try the exercises in `exercises/05-apis/`!

### Key Concepts to Remember

1. **APIs** let programs communicate over the internet
2. **HTTP methods**: GET (retrieve), POST (create), PUT (update), DELETE (remove)
3. **JSON** is the most common data format for APIs
4. **Status codes**: 200 (success), 404 (not found), 500 (server error)
5. **Parameters** add extra information to requests
6. **Headers** include metadata like authentication
7. Always handle **errors and timeouts**

## Why This Matters for AI Agents

APIs are fundamental to how AI agents work:

- **Tool calling** - AI agents use APIs as "tools" to accomplish tasks
- **External data** - Agents fetch information from the web
- **Integration** - Agents can control other services (GitHub, Slack, etc.)
- **Real-time info** - Agents get current data instead of relying on old training data

When you ask an AI agent to "check the weather" or "search GitHub," it's using APIs behind the scenes!

Modern AI agents are essentially:
1. A decision-making AI model
2. A collection of tools (APIs/functions)
3. Logic to decide which tool to use and how

You now understand the foundation of how AI agents interact with the world! 🎉

---

**Next:** Build your own AI agent in `projects/simple-agent/`!
