# Lesson 6 Exercises: Coding with AI Partners

These exercises will teach you how to work effectively with Warp to build real programs!

## Exercise 1: Your First AI Build - Todo List Manager

**Objective**: Learn the agentic development workflow

### Part A: Build It
Ask Warp to create a todo list program with these features:
- Menu-driven interface (add, complete, view, quit)
- Save tasks to `todos.txt`
- Load tasks on startup
- Mark completed tasks with [X]

### Part B: Review It
Before running the code, answer these questions by reading it:
1. Which functions handle file operations?
2. How does it store whether a task is complete?
3. What happens if `todos.txt` doesn't exist?
4. Where is the main program loop?

### Part C: Test It
Run the program and test:
- Add 3 tasks
- Complete 1 task
- Quit and restart - do tasks persist?
- Try adding an empty task - what happens?
- Try invalid menu choices

### Part D: Improve It
Ask Warp to add these features:
- Delete a task
- Edit an existing task
- Show only incomplete tasks
- Add priority levels (high, medium, low)

### Part E: Understand It
Pick 3 lines of code you don't fully understand and ask Warp to explain them in detail.

## Exercise 2: Dice Rolling Simulator

**Objective**: Practice prompting, testing, and iterating

### Your Prompt
Write a clear prompt asking Warp to build a dice rolling simulator that:
- Asks how many dice to roll (1-6)
- Rolls that many 6-sided dice
- Shows each individual result
- Shows the total
- Asks if user wants to roll again

### Your Tasks
1. Review the code before running
2. Test with different numbers of dice
3. Try edge cases: 0 dice, 7 dice, negative numbers
4. Ask Warp to fix any issues you find
5. Add a feature: track highest roll in the session

## Exercise 3: Password Generator

**Objective**: Build something useful while learning security concepts

### Your Prompt
Ask Warp to create a password generator that:
- Asks user for password length (8-50 characters)
- Generates a random password with:
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special symbols (!@#$%^&*)
- Shows the generated password
- Asks if user wants another password
- Saves passwords to `passwords.txt` with a label

### Your Tasks
1. Test with different password lengths
2. Generate 5 passwords and check they're all different
3. Verify passwords contain all character types
4. Check the saved file format
5. Ask Warp to add: copy password to clipboard (hint: use `pyperclip` library)

## Exercise 4: Quiz Game

**Objective**: Work with data structures and logic

### Your Prompt
Ask Warp to create a multiple choice quiz game:
- 5 questions about Python (you choose the questions!)
- Each question has 4 options (A, B, C, D)
- User selects an answer
- Program shows if correct/incorrect
- Final score shown at end
- Percentage calculated
- Ask if user wants to play again

### Your Tasks
1. Review how questions are stored (probably a list of dictionaries)
2. Test answering all correctly
3. Test answering all incorrectly
4. Test invalid inputs (E, 5, empty)
5. Ask Warp to add:
   - Randomize question order
   - Track high score across sessions
   - Show correct answer when wrong

## Exercise 5: Build Your Own Project

**Objective**: Apply everything you've learned

Choose ONE of these or create your own:

### Option A: Simple Expense Tracker
- Add expenses with amount and category
- View all expenses
- See total by category
- Save to file

### Option B: Word Guessing Game
- Computer picks a random word
- User guesses letters
- Show progress (like Hangman)
- Limited guesses

### Option C: Study Flashcards
- Create flashcard decks
- Quiz yourself
- Track which cards you get wrong
- Focus on difficult cards

### Option D: Your Idea!
Build something YOU actually want to use

### Requirements
1. Write a clear, detailed prompt
2. Review all generated code
3. Test thoroughly
4. Iterate at least 3 times to improve it
5. Add at least one feature Warp didn't initially include
6. Explain how every part works

## Exercise 6: Code Review Challenge

**Objective**: Practice reading and improving code

Ask Warp to generate a "number guessing game" but DON'T give specific requirements. Just say:
```
Create a number guessing game in Python
```

Then:
1. Read the code it generates
2. List 5 improvements you'd like
3. Ask Warp to implement them one at a time
4. Compare the before and after

This teaches you how to take basic code and make it great!

## Exercise 7: Debugging Practice

**Objective**: Learn to debug with AI help

1. Ask Warp to create a "simple calculator" program
2. Run it and find at least 2 edge cases that break it
3. Copy the error messages
4. Ask Warp: "I got this error when I did X. Can you fix it?"
5. Verify the fix works
6. Find another edge case and repeat

This teaches you the debugging workflow with AI!

## Reflection Questions

After completing these exercises, answer:

1. **What was easier with AI than manual coding?**
2. **What was harder or more confusing?**
3. **How much of the generated code did you understand?**
4. **What questions did you ask Warp most often?**
5. **Did you find any bugs in AI-generated code?**
6. **What's one thing you learned from reading AI code?**
7. **What would you build next?**

## Tips for Success

- **Don't rush** - Take time to read and understand the code
- **Test everything** - AI makes mistakes, your job is to catch them
- **Ask questions** - If you don't understand something, ask Warp to explain
- **Iterate** - First version doesn't have to be perfect
- **Stay involved** - You're the boss, AI is the helper
- **Have fun** - Build things you actually want to use!

---

**When you're done**: Show your dad what you built and explain how it works!
