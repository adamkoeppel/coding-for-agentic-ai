# Lesson 6: Coding with AI Partners

## The New Way to Code

You've learned Python basics manually - variables, functions, loops, files, and APIs. Now you're ready to **supercharge** your coding with AI.

**Here's the approach**: For every concept, you'll:
1. **Understand** it manually (you already did this in Lessons 1-5!)
2. **Build with AI** - create something bigger, faster
3. **Review and improve** - use your knowledge to verify and enhance

## Your First AI Coding Session

Let's build something that would take an hour manually, but 5 minutes with AI.

### Task: Build a Personal Todo List Manager

**What it should do**:
- Add tasks to a list
- Mark tasks as complete
- Show all tasks
- Save tasks to a file so they persist
- Load tasks when the program starts

**Your job**: Describe this to Warp and watch it build!

### Step 1: The Prompt
Try asking Warp:
```
Create a Python todo list program that:
- Shows a menu with options to add tasks, complete tasks, view all tasks, or quit
- Saves tasks to a file called 'todos.txt'
- Loads existing tasks when the program starts
- Marks completed tasks with [X]
```

### Step 2: Review the Code
When Warp generates the code, **you must**:
- Read through it line by line
- Identify concepts you learned (variables, functions, loops, file operations)
- Look for anything unfamiliar and ask Warp to explain it
- Think: "Would I have written it this way?"

### Step 3: Test It
Run the program and try:
- Adding several tasks
- Completing some tasks
- Quitting and restarting (do tasks persist?)
- Edge cases: empty input, invalid menu choices

### Step 4: Improve It
Based on your testing, ask Warp to:
- Fix any bugs you found
- Add features you thought of
- Improve the user interface
- Add input validation

## The Power of AI: What Would Take Hours, Takes Minutes

**What you just built includes**:
- User input and validation
- Control flow (menus and loops)
- Data structures (lists)
- File persistence
- Error handling

**Manually**, you'd need to:
- Write 100+ lines of code
- Debug syntax errors
- Test edge cases
- Refactor messy code

**With AI**, you:
- Described what you wanted
- Got working code in seconds
- Focused on testing and improvements
- Learned new patterns by reading the code

## Your Role: The Architect, Not the Builder

Think of it like building a house:
- **Before AI**: You were laying every brick yourself
- **With AI**: You're the architect who designs, reviews, and ensures quality

**You need to know**:
- What makes a good design
- How to read blueprints (code)
- When something looks wrong
- What questions to ask the builder (AI)

## Practical Exercise: Build 3 Programs

Now build these programs using Warp. For each one:
1. Write a clear prompt describing what you want
2. Review the generated code
3. Test thoroughly
4. Ask for improvements
5. Explain to yourself (or your dad!) how the code works

### Program 1: Dice Rolling Simulator
- Roll 1-6 dice at once
- Show individual results and total
- Keep rolling until user quits

### Program 2: Simple Password Generator
- Ask user for password length
- Generate random password with letters, numbers, symbols
- Let user generate multiple passwords
- Save passwords to a file (with a label for each)

### Program 3: Quiz Game
- Ask 5 multiple choice questions
- Keep score
- Show final score and percentage
- Ask if user wants to play again

## Reading AI-Generated Code: A Checklist

For every program Warp creates, verify:
- ✅ **Imports**: Are all libraries available? Do you understand what they do?
- ✅ **Functions**: Is code organized into logical functions?
- ✅ **Variables**: Are names clear and meaningful?
- ✅ **Comments**: Is complex logic explained?
- ✅ **Error handling**: What happens with bad input?
- ✅ **Edge cases**: Does it handle empty input, zeros, etc.?

## When You Don't Understand Something

**Always ask Warp to explain!** Try prompts like:
- "Explain what the `random.choice()` function does"
- "Why did you use a while loop here instead of a for loop?"
- "What does `with open()` do differently than just `open()`?"
- "Can you add comments explaining each function?"

## The 80/20 Rule

With AI coding:
- **20% of time**: Describing and prompting
- **80% of time**: Reading, testing, and refining

This is good! You're learning by:
- Reading real, working code
- Testing edge cases
- Understanding design decisions
- Iterating toward better solutions

## Challenge: Build Something You Want

Now that you see the power, build something YOU actually want:
- A game you'd play
- A tool you'd use
- A program that solves a real problem for you

Work with Warp to build it, but **stay involved**:
- Make decisions about features
- Review and understand all code
- Test thoroughly
- Iterate until it's exactly what you want

## Key Mindset Shifts

**Traditional coding**: "I need to know everything before I start"
**Agentic coding**: "I need to know enough to guide and verify"

**Traditional coding**: "Every error is my fault"
**Agentic coding**: "Errors are opportunities to learn and improve the prompt"

**Traditional coding**: "Building takes forever"
**Agentic coding**: "Building is fast, understanding and refining is where I add value"

## Important: You're Still Learning to Code

Using AI doesn't mean you're not coding. You're:
- **Designing** systems
- **Reading** code constantly
- **Debugging** and testing
- **Making decisions** about architecture
- **Learning patterns** from generated code

These are all critical coding skills!

## Next Steps

Complete the exercises in `exercises/06-agentic-coding/` to practice this new workflow.

Then move to `07-advanced-agentic-patterns.md` to learn advanced techniques like:
- Breaking big projects into pieces
- Debugging with AI
- Refactoring existing code
- Building with external libraries

---

**Remember**: AI makes you faster and more capable, but your judgment and understanding are what make you a great developer!
