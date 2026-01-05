# Lesson 7: Advanced Agentic Development Patterns

## You're Ready for the Next Level

You've learned to work with Warp to build programs. Now let's learn advanced techniques that professional developers use with AI.

## Pattern 1: Iterative Refinement

**The Strategy**: Start simple, then improve in steps.

### Example: Building a Weather App

**❌ Bad approach**: Ask for everything at once
```
Build a weather app with current weather, 7-day forecast, location search, 
temperature conversion, weather alerts, historical data, and a GUI
```

**✅ Good approach**: Build incrementally
```
Step 1: "Create a Python program that fetches current weather for a city using 
the OpenWeatherMap API"

[Test it, make sure it works]

Step 2: "Add a 5-day forecast to the weather program"

[Test the new feature]

Step 3: "Add temperature unit conversion (F to C)"

[And so on...]
```

**Why this works**:
- Easier to review each piece
- Catch problems early
- Learn as you go
- Build exactly what you want

### Your Turn
Build a "Habit Tracker" app using iterative refinement:
1. Start: Track one habit per day (yes/no)
2. Add: Track multiple habits
3. Add: Show streak (days in a row)
4. Add: Show statistics
5. Add: Export to CSV

Ask Warp to implement each step, test it, then move to the next.

## Pattern 2: Breaking Down Big Projects

**The Strategy**: Divide complex projects into smaller, manageable pieces.

### Example: Building a Text Adventure Game

Don't ask for the whole game at once. Break it into:

**Phase 1: Core Engine**
- Room system (moving between locations)
- Inventory system
- Basic commands (go, take, look)

**Phase 2: Content**
- Create the map
- Add items
- Write descriptions

**Phase 3: Game Mechanics**
- Puzzles
- Win/lose conditions
- Save/load game

**Phase 4: Polish**
- Better text formatting
- Help system
- Easter eggs

Ask Warp to build each phase completely before moving to the next.

### Your Turn
Choose a big project idea and break it into 4-6 phases. Write out what each phase should accomplish before you start coding.

## Pattern 3: Debugging with AI

**The Strategy**: Provide context, not just error messages.

### Example: Debugging Workflow

**❌ Not helpful**:
```
This doesn't work, fix it
```

**✅ Very helpful**:
```
When I run the todo list program and try to delete task #5, 
I get this error:

IndexError: list index out of range

I only have 3 tasks in the list. I think the problem is that 
the program uses 1-based numbering for display but tries to 
access the list with that number directly (which is 0-based).

Can you fix the delete function to handle this correctly?
```

**What makes this good**:
- Describes what you did
- Includes the error
- Explains your hypothesis
- Asks for a specific fix

### Practice This
Take any program you've built, intentionally break it (delete a line, change something), then practice explaining the problem to Warp with full context.

## Pattern 4: Code Review and Refactoring

**The Strategy**: After something works, make it better.

### What to Ask Warp to Review

**Structure**:
- "Are these functions organized logically?"
- "Should any of these be split into smaller functions?"
- "Is there repeated code that could be consolidated?"

**Readability**:
- "Add comments explaining the complex parts"
- "Suggest better variable names"
- "Show me a more Pythonic way to write this"

**Robustness**:
- "What edge cases am I missing?"
- "Add error handling for invalid inputs"
- "What happens if the file doesn't exist?"

### Example Refactoring Session

```
Me: "Here's my password generator code. Can you review it 
and suggest improvements?"

[Paste the code]

Warp: [Suggests improvements]

Me: "Great! Implement those changes. Also add input 
validation to ensure the password length is reasonable."

Warp: [Refactors the code]

Me: "Now add comments explaining the complex parts and 
docstrings for each function."

Warp: [Adds documentation]
```

### Your Turn
Pick your favorite program from Lesson 6 and do a full refactoring session:
1. Ask for structural improvements
2. Ask for better error handling  
3. Ask for better documentation
4. Compare before/after - what did you learn?

## Pattern 5: Learning New Libraries

**The Strategy**: Use AI to explore unfamiliar tools.

### Example: Learning a GUI Library

```
Me: "I want to add a graphical interface to my todo list 
using tkinter. Can you show me a simple example of a 
window with a list and an 'Add' button?"

Warp: [Provides basic example]

Me: "Explain what each part does - especially the layout 
manager and event binding"

Warp: [Explains the code]

Me: "Now convert my command-line todo app to use this GUI"

Warp: [Converts the application]

Me: "Add keyboard shortcuts - Enter to add, Delete to remove"

Warp: [Adds functionality]
```

**Key insight**: You learn the library by seeing it used in your own project!

### Your Turn
Pick ONE library you want to learn:
- **tkinter** - GUI applications
- **pygame** - Game development  
- **beautiful soup** - Web scraping
- **matplotlib** - Data visualization
- **discord.py** - Discord bots

Ask Warp to teach you by building something with it.

## Pattern 6: Code Explanation and Learning

**The Strategy**: Use AI-generated code as a learning tool.

### Questions to Always Ask

**For unfamiliar syntax**:
- "What does the `*args` parameter do?"
- "Explain this list comprehension"
- "Why use `with open()` instead of just `open()`?"

**For design decisions**:
- "Why did you create separate functions for this?"
- "Why use a dictionary here instead of a list?"
- "What's the advantage of this approach?"

**For alternatives**:
- "Show me two different ways to solve this"
- "What would be a simpler but less efficient approach?"
- "How would a professional developer write this?"

### Example Learning Session

```
Me: "Create a program that counts word frequency in a text file"

Warp: [Generates code using dictionaries and .get()]

Me: "Explain how the .get() method works and why you used it"

Warp: [Explains]

Me: "Show me an alternative way to write this without .get()"

Warp: [Shows alternative with try/except]

Me: "Which approach is better and why?"

Warp: [Compares approaches]
```

You just learned 3 things from one program!

## Pattern 7: Testing and Validation

**The Strategy**: Create comprehensive test cases with AI help.

### Example: Testing a Calculator

```
Me: "Here's my calculator program. Can you create a list 
of test cases I should try to make sure it works correctly?"

Warp: [Lists normal cases, edge cases, error cases]

Me: "Help me test each one systematically and fix any 
bugs we find"

Warp: [Guides through testing]
```

### Test Categories to Consider

**Normal cases**: Expected usage
- Add two positive numbers
- Multiply decimals
- Divide whole numbers

**Edge cases**: Unusual but valid
- Add zero
- Very large numbers
- Very small decimals

**Error cases**: Invalid input
- Divide by zero
- Non-numeric input
- Empty input

### Your Turn
Pick any program and ask Warp to:
1. Generate comprehensive test cases
2. Help you test each one
3. Fix any bugs discovered
4. Add error handling for edge cases

## Pattern 8: Building with External APIs

**The Strategy**: Learn to integrate real-world services.

### Example: Building with APIs

```
Me: "I want to build a program that shows the current 
price of Bitcoin. How do I get started?"

Warp: [Suggests CoinGecko API, shows basic request]

Me: "Create a program that fetches the price every 60 
seconds and shows if it went up or down"

Warp: [Builds the program]

Me: "Add error handling for when the API is down"

Warp: [Adds error handling]

Me: "Now add multiple cryptocurrencies"

Warp: [Extends functionality]
```

### Free APIs to Explore

- **OpenWeatherMap** - Weather data
- **JSONPlaceholder** - Fake data for testing
- **PokéAPI** - Pokemon data
- **NASA API** - Space data and images
- **CoinGecko** - Cryptocurrency prices
- **Chuck Norris API** - Random jokes

### Your Turn
Pick an API and build something:
1. Start with a simple request
2. Parse the response
3. Display it nicely
4. Add error handling
5. Make it interactive

## The Professional Agentic Developer Mindset

### You Are...
- **The architect** - You design the system
- **The reviewer** - You verify quality
- **The tester** - You ensure it works
- **The learner** - You understand how it works

### You Are NOT...
- Copying code blindly
- Accepting first attempts without review
- Skipping the testing phase
- Moving forward without understanding

## Real-World Workflow

Here's how professional developers use AI:

1. **Plan** - Sketch out what you want to build
2. **Prompt** - Describe the first piece to AI
3. **Review** - Read and understand the generated code
4. **Test** - Run it and try to break it
5. **Iterate** - Refine based on what you learned
6. **Document** - Ensure code is well-commented
7. **Repeat** - Build the next piece

## Challenge Project: Build Something Real

Use all these patterns to build a substantial project:

### Project Ideas

**1. Personal Dashboard**
- Weather, crypto prices, news headlines
- Updates every minute
- Save favorites
- Multiple pages/views

**2. Study Helper**
- Flashcards with spaced repetition
- Quiz generator
- Progress tracking
- Multiple subjects

**3. Simple Game Engine**
- Text adventure framework
- Inventory system
- Combat system
- Save/load functionality
- Level editor

**4. Automation Tool**
- File organizer (sort by type, date, size)
- Batch file renamer
- Duplicate finder
- Backup creator

### Requirements
- Use iterative refinement (4+ iterations)
- Break into phases (3+ phases)
- Learn one new library
- Full error handling
- Well documented
- Thoroughly tested
- Actually useful to you!

## Reflection

After completing this lesson, you should be able to:
- ✅ Break large projects into manageable pieces
- ✅ Debug effectively with AI assistance
- ✅ Refactor code for quality improvements
- ✅ Learn new libraries through AI
- ✅ Test systematically
- ✅ Build with external APIs
- ✅ Work like a professional developer

## Next Steps

You now have the skills to build almost anything! 

**Continue learning**:
- Build projects you actually want
- Explore new libraries and APIs
- Read code from other developers
- Contribute to open source
- Help others learn

**Remember**: The best way to learn is to build things you care about. What will you create?

---

**Congratulations!** You've completed the Agentic Development course. You're now equipped to build real software with AI as your partner. Keep coding, keep learning, and most importantly - have fun building! 🚀
