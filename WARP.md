# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Repository Overview

This is an educational repository designed to teach fundamental coding concepts and AI agent architecture to beginners. The codebase is intentionally simple and well-documented for learning purposes.

## Repository Structure

### Core Learning Path
The repository follows a progressive learning structure:

1. **lessons/** - Markdown tutorials covering Python fundamentals (5 lessons total)
   - Start here for conceptual understanding
   - Each lesson builds on previous concepts
   
2. **exercises/** - Hands-on practice problems corresponding to each lesson
   - Located in subdirectories (01-basics through 05-apis)
   - Each contains a README.md with exercise descriptions
   - Students should complete exercises before moving to next lesson

3. **projects/simple-agent/** - Capstone project demonstrating AI agent architecture
   - `agent.py` - Core agent class with tool execution and history tracking
   - `tools.py` - Collection of tools (functions) the agent can use
   - `main.py` - Demo scenarios showing agent capabilities

### Key Architecture Concepts

#### Agent System Design
The `projects/simple-agent/` demonstrates the fundamental agent pattern:
- **Tool Registry**: Dictionary mapping tool names to functions (`TOOLS` in tools.py)
- **Agent Class**: `SimpleAgent` maintains tool registry, execution history, and error handling
- **Execution Loop**: agent receives task → selects tool → executes with params → logs result → repeats

This mirrors how production AI agents (ChatGPT, Claude, etc.) operate, but with simplified decision-making logic instead of an LLM.

#### Tool Pattern
All tools in `tools.py` follow consistent conventions:
- Accept specific parameters
- Return dictionaries (either results or `{"error": "message"}`)
- Include docstrings describing purpose and parameters
- Handle exceptions gracefully

## Development Commands

### Setup
```bash
# Install dependencies (only requests library required)
pip install -r requirements.txt
```

### Running Code

#### Run the simple agent demo
```bash
python projects/simple-agent/main.py
```

#### Run individual agent components
```bash
# Test agent class directly
python projects/simple-agent/agent.py

# Test tools independently
python -c "from projects.simple-agent.tools import search_github; print(search_github('python', 3))"
```

#### Run lesson examples
Lesson markdown files contain code blocks that can be copied and executed:
```bash
# Create a temporary file with lesson code and run it
python lesson_code.py
```

### Testing
This is a tutorial repository with no formal test suite. Students learn by:
1. Running code examples from lessons
2. Completing exercises (no automated checking)
3. Experimenting with modifications

## Code Conventions

### Educational Code Style
- **Verbose over clever**: Code prioritizes readability and learning over brevity
- **Extensive comments**: Docstrings and inline comments explain "why" not just "what"
- **Type hints**: Generally avoided to reduce complexity for beginners
- **Error handling**: Explicit try/except blocks rather than implicit error propagation
- **No frameworks**: Pure Python to avoid abstraction layers

### Naming Conventions
- Variables and functions: `snake_case` (Python standard)
- Classes: `PascalCase` (e.g., `SimpleAgent`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `TOOLS`)

## Adding New Content

### Adding a New Tool
When extending the agent with new tools:

1. Add function to `tools.py` following the pattern:
```python
def tool_name(param1, param2):
    """Brief description.
    
    Args:
        param1: Description
        param2: Description
    
    Returns:
        Result dict or error dict
    """
    try:
        # implementation
        return {"result": value}
    except Exception as e:
        return {"error": str(e)}
```

2. Register in `TOOLS` dictionary at bottom of `tools.py`

3. Tool is immediately available to agent via `agent.use_tool("tool_name", param1=val1, param2=val2)`

### Adding a New Lesson
Follow the existing lesson structure:
- Create `lessons/0X-topic-name.md` with theory and examples
- Create `exercises/0X-topic/README.md` with practice problems
- Update main README.md to reference new lesson in course structure

## Common Patterns

### Tool Execution Pattern
```python
agent = SimpleAgent(name="BotName")
result = agent.use_tool("tool_name", param="value")

# Always check for errors
if isinstance(result, dict) and "error" in result:
    print(f"Error: {result['error']}")
else:
    # Process successful result
    print(result)
```

### Task Sequence Pattern
```python
tasks = [
    {"tool": "tool1", "params": {"key": "value"}},
    {"tool": "tool2", "params": {}},
]
results = agent.run_task(tasks)
# Automatically stops on first error
```

## Important Notes for AI Assistants

- This is a **teaching repository** - maintain code simplicity and clarity over optimization
- When suggesting changes, explain concepts at a beginner level
- Preserve existing patterns and conventions for consistency across lessons
- API calls (GitHub, joke API) may fail due to rate limits - this is intentional for teaching error handling
- File operations in tools.py use relative paths - they execute in the current working directory
- The agent doesn't use actual AI/LLMs - it's a demonstration of the agent pattern with hardcoded logic
