# Lesson 4: Working with Files

## Why Files Matter

Files let programs save and load data. AI agents constantly read and write files - it's one of their most important abilities!

## Reading Files

### Reading the Entire File

```python
# Open and read a file
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

# The 'with' statement automatically closes the file
```

### Reading Line by Line

```python
# Read all lines into a list
with open("example.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        print(line)

# Or read one line at a time
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes whitespace
```

## Writing Files

### Writing Text

```python
# Write to a file (creates new or overwrites existing)
with open("output.txt", "w") as file:
    file.write("Hello, world!\n")
    file.write("This is a new line.\n")

# Append to a file (adds to the end)
with open("output.txt", "a") as file:
    file.write("This line is appended.\n")
```

### Writing Multiple Lines

```python
lines = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]

with open("output.txt", "w") as file:
    file.writelines(lines)
```

## File Paths

```python
import os

# Get current directory
current_dir = os.getcwd()
print(current_dir)

# Join paths (works on any operating system)
file_path = os.path.join("data", "example.txt")

# Check if file exists
if os.path.exists("example.txt"):
    print("File exists!")

# Check if path is a file or directory
print(os.path.isfile("example.txt"))
print(os.path.isdir("data"))
```

## Working with Directories

```python
import os

# Create a directory
os.makedirs("new_folder", exist_ok=True)

# List files in a directory
files = os.listdir(".")
for file in files:
    print(file)

# Get just .txt files
txt_files = [f for f in os.listdir(".") if f.endswith(".txt")]
```

## Practical Example: Log File Analyzer

```python
def analyze_log(filename):
    """Analyze a log file and count errors"""
    error_count = 0
    warning_count = 0
    
    with open(filename, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
            elif "WARNING" in line:
                warning_count += 1
    
    return error_count, warning_count

# Use it
errors, warnings = analyze_log("app.log")
print(f"Errors: {errors}, Warnings: {warnings}")
```

## Working with JSON

JSON is a common format for storing structured data:

```python
import json

# Write data to JSON file
data = {
    "name": "Alice",
    "age": 14,
    "hobbies": ["coding", "gaming", "reading"]
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

# Read data from JSON file
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(loaded_data["name"])
    print(loaded_data["hobbies"])
```

## Working with CSV

CSV (Comma-Separated Values) files are great for tabular data:

```python
import csv

# Write CSV
data = [
    ["Name", "Age", "Score"],
    ["Alice", 14, 95],
    ["Bob", 15, 87],
    ["Charlie", 14, 92]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Read CSV
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```

## Error Handling with Files

Always handle potential errors:

```python
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")
except PermissionError:
    print("No permission to read this file!")
except Exception as e:
    print(f"An error occurred: {e}")
```

## Practical Project: Simple Note-Taking App

```python
import os

NOTES_FILE = "my_notes.txt"

def add_note(note):
    """Add a note to the file"""
    with open(NOTES_FILE, "a") as file:
        file.write(note + "\n")
    print("Note added!")

def view_notes():
    """Display all notes"""
    if not os.path.exists(NOTES_FILE):
        print("No notes yet!")
        return
    
    with open(NOTES_FILE, "r") as file:
        notes = file.readlines()
        for i, note in enumerate(notes, 1):
            print(f"{i}. {note.strip()}")

def search_notes(keyword):
    """Search for notes containing a keyword"""
    if not os.path.exists(NOTES_FILE):
        print("No notes yet!")
        return
    
    with open(NOTES_FILE, "r") as file:
        for i, note in enumerate(file, 1):
            if keyword.lower() in note.lower():
                print(f"{i}. {note.strip()}")

# Use the note app
add_note("Learn Python functions")
add_note("Practice file operations")
view_notes()
search_notes("Python")
```

## Practice Exercises

Try the exercises in `exercises/04-files/`!

### Key Concepts to Remember

1. Use **`with open()`** to automatically close files
2. **"r"** reads, **"w"** writes (overwrites), **"a"** appends
3. **`readlines()`** reads all lines into a list
4. **`os`** module helps work with paths and directories
5. **JSON** is great for structured data
6. **CSV** is great for tabular data
7. Always handle **file errors** with try/except

## Why This Matters for AI Agents

File operations are crucial for AI agents:

- **Reading files** - Agents read code, documentation, and data files to understand context
- **Writing files** - Agents create new files or modify existing ones
- **Searching files** - Agents search through codebases to find relevant information
- **Organizing files** - Agents work with directory structures and file paths

When you ask an AI agent to "fix a bug in main.py," the agent:
1. Reads the file to understand the code
2. Identifies the problem
3. Writes the fixed version back to the file

Every coding assistant you use relies heavily on file operations!

---

**Next:** Move on to `05-apis-and-http.md` to learn about communicating with external services.
