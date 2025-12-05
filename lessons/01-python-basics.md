# Lesson 1: Python Basics

## What is Python?

Python is a programming language that lets you tell a computer what to do. It's like giving instructions to a very smart (but very literal) assistant.

## Variables: Storing Information

A variable is like a labeled box where you can store information.

```python
# Create a variable
name = "Alex"
age = 12
favorite_number = 7

# Print variables to see their values
print(name)
print(age)
print(favorite_number)
```

**Try it yourself:** Create variables for your name, age, and favorite color, then print them.

## Data Types: Different Kinds of Information

Python has different types of data:

### Strings (text)
```python
message = "Hello, world!"
game = "Minecraft"
```

### Numbers
```python
# Integers (whole numbers)
score = 100
lives = 3

# Floats (decimal numbers)
temperature = 98.6
pi = 3.14159
```

### Booleans (True/False)
```python
is_raining = False
is_fun = True
game_over = False
```

## Basic Operations

### Math with Numbers
```python
# Addition
total = 5 + 3
print(total)  # Prints: 8

# Subtraction
difference = 10 - 4
print(difference)  # Prints: 6

# Multiplication
product = 6 * 7
print(product)  # Prints: 42

# Division
quotient = 20 / 4
print(quotient)  # Prints: 5.0

# Exponents (powers)
squared = 5 ** 2
print(squared)  # Prints: 25
```

### Working with Strings
```python
# Combining strings (concatenation)
first_name = "John"
last_name = "Smith"
full_name = first_name + " " + last_name
print(full_name)  # Prints: John Smith

# Repeating strings
laugh = "ha" * 3
print(laugh)  # Prints: hahaha

# String length
message = "Python is cool"
length = len(message)
print(length)  # Prints: 14
```

## Comments: Notes for Humans

```python
# This is a comment - Python ignores it
# Use comments to explain your code

age = 15  # You can also put comments at the end of lines

"""
This is a multi-line comment.
You can write several lines of notes.
Useful for longer explanations.
"""
```

## Input: Getting Information from Users

```python
# Ask the user for their name
name = input("What is your name? ")
print("Hello, " + name + "!")

# Ask for a number (need to convert from string)
age = int(input("How old are you? "))
print("Next year you'll be " + str(age + 1))
```

## Practice Exercises

Now try the exercises in `exercises/01-basics/`!

### Key Concepts to Remember

1. **Variables** store information with a name
2. **Data types** include strings (text), integers (whole numbers), floats (decimals), and booleans (True/False)
3. **Operations** let you do math and manipulate data
4. **Comments** help explain your code to other people (and future you!)
5. **Input** lets you get information from users

## Why This Matters for AI Agents

AI agents work with variables and data types constantly:
- They store information about the task they're working on
- They process different types of data (text, numbers, etc.)
- They perform operations to transform data
- They take input from users and produce output

Understanding these basics helps you see how agents "think" about data!

---

**Next:** Move on to `02-control-flow.md` to learn how to make decisions in code.
