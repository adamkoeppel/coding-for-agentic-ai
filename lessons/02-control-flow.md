# Lesson 2: Control Flow

## Making Decisions in Code

Control flow lets your program make decisions and repeat actions. This is where code becomes really powerful!

## If Statements: Making Choices

```python
temperature = 75

if temperature > 80:
    print("It's hot outside!")
elif temperature > 60:
    print("Nice weather!")
else:
    print("It's cold!")
```

### Comparison Operators

```python
# Equal to
5 == 5  # True
5 == 3  # False

# Not equal to
5 != 3  # True

# Greater than / Less than
10 > 5   # True
3 < 8    # True

# Greater than or equal to / Less than or equal to
5 >= 5   # True
3 <= 2   # False
```

### Logical Operators

Combine multiple conditions:

```python
age = 15
has_permission = True

# AND - both must be true
if age >= 13 and has_permission:
    print("You can play the game")

# OR - at least one must be true
is_weekend = True
is_holiday = False

if is_weekend or is_holiday:
    print("No school today!")

# NOT - reverses the boolean
is_raining = False
if not is_raining:
    print("You can go outside!")
```

## Loops: Repeating Actions

### For Loops: Count Through Things

```python
# Count from 0 to 4
for i in range(5):
    print(i)
# Output: 0, 1, 2, 3, 4

# Count from 1 to 5
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 11, 2):
    print(i)
# Output: 0, 2, 4, 6, 8, 10

# Loop through items in a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print("I like " + fruit)
```

### While Loops: Repeat While Condition is True

```python
# Count down
countdown = 5
while countdown > 0:
    print(countdown)
    countdown = countdown - 1
print("Blast off!")

# Keep asking until valid answer
answer = ""
while answer != "yes":
    answer = input("Do you want to continue? (yes/no) ")
```

### Break and Continue

```python
# Break: exit the loop early
for i in range(10):
    if i == 5:
        break  # Stop the loop when i is 5
    print(i)
# Output: 0, 1, 2, 3, 4

# Continue: skip to next iteration
for i in range(5):
    if i == 2:
        continue  # Skip 2
    print(i)
# Output: 0, 1, 3, 4
```

## Lists: Working with Multiple Items

```python
# Create a list
scores = [95, 87, 92, 88, 100]

# Access items by index (starts at 0)
print(scores[0])  # First item: 95
print(scores[2])  # Third item: 92

# Change an item
scores[1] = 90

# Add items
scores.append(85)

# Get list length
print(len(scores))

# Loop through a list
for score in scores:
    if score >= 90:
        print(f"{score} is an A!")
```

## Practical Example: A Simple Game

```python
# Number guessing game
secret_number = 7
guesses_left = 3

print("I'm thinking of a number between 1 and 10")

while guesses_left > 0:
    guess = int(input("Your guess: "))
    
    if guess == secret_number:
        print("You got it! 🎉")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")
    
    guesses_left = guesses_left - 1
    print(f"Guesses left: {guesses_left}")

if guesses_left == 0:
    print(f"Game over! The number was {secret_number}")
```

## Practice Exercises

Try the exercises in `exercises/02-control-flow/`!

### Key Concepts to Remember

1. **If statements** make decisions based on conditions
2. **Comparison operators** (==, !=, >, <, >=, <=) compare values
3. **Logical operators** (and, or, not) combine conditions
4. **For loops** repeat a specific number of times
5. **While loops** repeat as long as a condition is true
6. **Lists** store multiple items in order
7. **Break** exits a loop, **continue** skips to the next iteration

## Why This Matters for AI Agents

AI agents use control flow constantly:
- **If statements** help agents decide what action to take
- **Loops** let agents repeat tasks (like searching through files)
- **Lists** help agents track multiple items (like a to-do list)
- **Conditions** help agents determine when they're done with a task

When you ask an AI agent to "fix all the bugs," it uses loops and conditions to go through each file, check for problems, and decide what to fix!

---

**Next:** Move on to `03-functions.md` to learn how to organize code into reusable blocks.
