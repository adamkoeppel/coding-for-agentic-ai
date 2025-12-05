# Simple AI Agent Project

Build your own AI agent from scratch! This project demonstrates the core concepts of how AI agents work.

## What You'll Build

A simple agent that can:
- Use multiple tools (functions) to accomplish tasks
- Make decisions about which tool to use
- Keep track of its actions
- Handle errors gracefully

## Project Structure

- `agent.py` - The main agent class
- `tools.py` - Available tools the agent can use
- `main.py` - Example usage of the agent

## Concepts You'll Learn

1. **Tool System** - How agents use functions as "tools"
2. **Decision Making** - How agents choose which tool to use
3. **Context Management** - How agents remember what they've done
4. **Error Handling** - How agents deal with failures

## Getting Started

1. Read through `tools.py` to see available tools
2. Study `agent.py` to understand the agent structure
3. Run `main.py` to see the agent in action
4. Modify and extend the agent with your own tools!

## Challenge Exercises

After completing the basic project:

1. **Add a New Tool** - Create a tool that fetches weather data
2. **Tool Chaining** - Make the agent use multiple tools in sequence
3. **Memory System** - Give the agent persistent memory across runs
4. **Natural Language** - Parse simple commands like "search for Python repos"

## Understanding AI Agents

This simple agent demonstrates the core loop that ALL AI agents use:

```
1. Receive a task/goal
2. Decide which tool to use
3. Execute the tool with appropriate parameters
4. Check the result
5. Repeat until task is complete
```

Real AI agents (like ChatGPT with tools) work the same way, but with:
- An AI model making the decisions (instead of simple logic)
- More sophisticated tools
- Better error handling and retry logic
- More context awareness

By building this, you understand the foundation! 🚀
