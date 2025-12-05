# Lesson 3: Functions

## What are Functions?

Functions are reusable blocks of code that perform a specific task. Think of them as mini-programs within your program!

## Creating Basic Functions

```python
# Define a function
def greet():
    print("Hello, world!")

# Call the function
greet()  # Output: Hello, world!
```

## Functions with Parameters

Parameters let you pass information into a function:

```python
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")  # Output: Hello, Alice!
greet_person("Bob")    # Output: Hello, Bob!

# Multiple parameters
def introduce(name, age):
    print(f"Hi, I'm {name} and I'm {age} years old.")

introduce("Sam", 14)
```

## Return Values

Functions can send back results using `return`:

```python
def add(a, b):
    result = a + b
    return result

# Use the returned value
sum = add(5, 3)
print(sum)  # Output: 8

# Can use directly in expressions
total = add(10, 20) + add(5, 5)
print(total)  # Output: 40
```

## Default Parameters

You can give parameters default values:

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Output: Hello, Alice!
greet("Bob", "Hi")          # Output: Hi, Bob!
greet("Charlie", "Howdy")   # Output: Howdy, Charlie!
```

## Practical Examples

### Calculator Functions

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b

# Use the calculator
print(add(10, 5))       # 15
print(subtract(10, 5))  # 5
print(multiply(10, 5))  # 50
print(divide(10, 5))    # 2.0
```

### String Processing

```python
def make_uppercase(text):
    return text.upper()

def count_words(text):
    words = text.split()
    return len(words)

def reverse_text(text):
    return text[::-1]

message = "Hello world"
print(make_uppercase(message))  # HELLO WORLD
print(count_words(message))     # 2
print(reverse_text(message))    # dlrow olleH
```

### Validation Function

```python
def is_valid_age(age):
    """Check if age is between 0 and 120"""
    return 0 <= age <= 120

def is_even(number):
    """Check if a number is even"""
    return number % 2 == 0

print(is_valid_age(25))   # True
print(is_valid_age(150))  # False
print(is_even(4))         # True
print(is_even(7))         # False
```

## Scope: Where Variables Live

Variables created inside functions only exist inside those functions:

```python
def my_function():
    inside_var = "I'm inside!"
    print(inside_var)

my_function()
# print(inside_var)  # This would cause an error!

# Global variables can be used inside functions
outside_var = "I'm outside!"

def another_function():
    print(outside_var)  # This works!

another_function()
```

## Documenting Functions

Use docstrings to explain what your functions do:

```python
def calculate_area(width, height):
    """
    Calculate the area of a rectangle.
    
    Parameters:
        width: The width of the rectangle
        height: The height of the rectangle
    
    Returns:
        The area (width * height)
    """
    return width * height
```

## Practice Project: Build a Tool Set

```python
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def is_palindrome(text):
    """Check if text reads the same forwards and backwards"""
    clean_text = text.lower().replace(" ", "")
    return clean_text == clean_text[::-1]

# Test the tools
print(celsius_to_fahrenheit(0))      # 32.0
print(fahrenheit_to_celsius(32))     # 0.0
print(is_palindrome("racecar"))      # True
print(is_palindrome("hello"))        # False
```

## Practice Exercises

Try the exercises in `exercises/03-functions/`!

### Key Concepts to Remember

1. **Functions** group code into reusable blocks
2. **Parameters** let you pass data into functions
3. **Return values** let functions send data back
4. **Default parameters** make functions more flexible
5. **Scope** determines where variables can be accessed
6. **Docstrings** document what functions do

## Why This Matters for AI Agents

Functions are THE MOST IMPORTANT concept for understanding AI agents:

- **AI agents are built on functions!** Each "tool" an agent can use is actually a function
- When you tell an agent to "search files," it calls a `search_files()` function
- When an agent "reads a file," it calls a `read_file()` function
- When an agent "edits code," it calls an `edit_file()` function

Think of an AI agent as a program that:
1. Decides which function (tool) to call
2. Figures out what parameters to pass
3. Uses the return value to decide what to do next

By understanding functions, you understand the foundation of how AI agents work!

---

**Next:** Move on to `04-working-with-files.md` to learn file operations.
