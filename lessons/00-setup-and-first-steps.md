# Lesson 0: Setup and First Steps

## Welcome to Programming!

This lesson will help you set up everything you need to start coding. If you've never used a terminal or written code before, don't worry - we'll go step by step!

## What You'll Need

You'll be using:
- **Terminal** (also called Command Line) - A text-based way to talk to your computer
- **Python** - The programming language you'll learn
- **Text Editor or IDE** - Where you'll write your code
- **This repository** - All the lessons and exercises

## Step 1: Open the Terminal

The terminal is a powerful way to control your computer using text commands.

**On Mac (which you're using)**:
1. Press `Command + Space` to open Spotlight
2. Type "Terminal" and press Enter
3. A window with text will open - this is your terminal!

**What you'll see**: Something like this:
```
YourName@MacBook ~ %
```

This is called the "command prompt" - it's waiting for you to type a command.

## Step 2: Understand Where You Are

In the terminal, you're always "in" a folder (also called a directory). Let's see where you are:

**Type this and press Enter**:
```bash
pwd
```

This means "Print Working Directory" - it shows your current location.

You should see something like:
```
/Users/YourName
```

This is your "home" folder.

## Step 3: Navigate to the Course Folder

Let's go to where this course is located.

**Type this command**:
```bash
cd ~/Documents/GitHub/coding-for-agentic-ai
```

**What this means**:
- `cd` = "Change Directory" (move to a different folder)
- `~` = shortcut for your home folder
- The rest is the path to this course

**Verify you're in the right place**:
```bash
pwd
```

You should see:
```
/Users/YourName/Documents/GitHub/coding-for-agentic-ai
```

**See what's in this folder**:
```bash
ls
```

This lists all files and folders. You should see:
- `lessons/`
- `exercises/`
- `projects/`
- `README.md`
- And more!

## Step 4: Check if Python is Installed

Python might already be on your Mac. Let's check:

```bash
python3 --version
```

You should see something like:
```
Python 3.11.5
```

If you see a version number (anything 3.8 or higher), you're good!

**If Python is NOT installed**, ask your dad to help install it from python.org

## Step 5: Create a Virtual Environment

A virtual environment is like a separate workspace for this project. It keeps all the Python libraries for this course separate from other projects.

**Create the virtual environment**:
```bash
python3 -m venv venv
```

**What this does**:
- `python3 -m venv` = Use Python to create a virtual environment
- `venv` = Name of the folder where it will be stored

This takes a few seconds. When it's done, you'll see a new folder called `venv/`

**Activate the virtual environment**:
```bash
source venv/bin/activate
```

**You'll know it worked** when you see `(venv)` at the start of your command prompt:
```
(venv) YourName@MacBook coding-for-agentic-ai %
```

**Important**: You need to activate the virtual environment every time you open a new terminal window to work on this course!

## Step 6: Install Required Packages

Now let's install the Python libraries you'll need:

```bash
pip install -r requirements.txt
```

**What this does**:
- `pip` = Python's package installer
- `install` = Install packages
- `-r requirements.txt` = Read the list from this file

You'll see text scrolling as it installs. This takes about 30 seconds.

When it's done, you'll see:
```
Successfully installed requests-2.31.0
```

## Step 7: Choose Your Code Editor

You need somewhere to write and edit code. Here are your options:

### Option A: VS Code (Recommended for Beginners)
- Free, popular, lots of features
- Download from: https://code.visualstudio.com
- After installing, you can open files from terminal with: `code filename.py`

### Option B: Warp's Built-in Editor
- Since you're using Warp, you can use its built-in file editor
- Just click on files in the file tree on the left

### Option C: Simple Text Editor
- Use TextEdit (comes with Mac) or Sublime Text
- Just make sure to save files with `.py` extension

**For now, try opening a lesson file to test**:
If using VS Code:
```bash
code lessons/01-python-basics.md
```

Or just open it in any text reader to view.

## Step 8: Create Your First Python File

Let's make sure everything works!

**Create a new file called `hello.py`**:
```bash
touch hello.py
```

**Open it in your editor** (if using VS Code):
```bash
code hello.py
```

**Type this code in the file**:
```python
print("Hello, world!")
print("My name is [YOUR NAME]")
print("I'm learning to code!")
```

**Save the file** (Command + S)

**Run your first program**:
```bash
python hello.py
```

**You should see**:
```
Hello, world!
My name is [YOUR NAME]
I'm learning to code!
```

🎉 **Congratulations!** You just wrote and ran your first Python program!

## Common Terminal Commands You'll Use

Here are the commands you'll use most often:

### Navigation
- `pwd` - Show current folder
- `ls` - List files in current folder
- `cd foldername` - Go into a folder
- `cd ..` - Go up one folder
- `cd ~` - Go to home folder

### Files
- `touch filename.py` - Create a new file
- `cat filename.py` - Display file contents
- `rm filename.py` - Delete a file (careful!)

### Python
- `python filename.py` - Run a Python program
- `python` - Start Python interactive mode (type `exit()` to leave)

### Virtual Environment
- `source venv/bin/activate` - Activate virtual environment
- `deactivate` - Deactivate virtual environment

## Your Setup Checklist

Before moving to Lesson 1, make sure you can do all of these:

- ✅ Open the terminal
- ✅ Navigate to the course folder with `cd`
- ✅ Activate the virtual environment (you see `(venv)` in prompt)
- ✅ Create a Python file
- ✅ Edit the file in your code editor
- ✅ Run the file with `python filename.py`
- ✅ See the output in the terminal

## Tips for Working in the Terminal

**Do's**:
- ✅ Read error messages - they tell you what went wrong!
- ✅ Use Tab to auto-complete folder/file names
- ✅ Use the up arrow to repeat previous commands
- ✅ Keep the terminal open while you code

**Don'ts**:
- ❌ Don't randomly type commands you don't understand
- ❌ Don't use `rm` command unless you're sure
- ❌ Don't forget to activate your virtual environment
- ❌ Don't panic if you get an error - read it carefully!

## Troubleshooting

**"Command not found"**: You might have a typo. Check your spelling!

**"No such file or directory"**: You're not in the right folder. Use `pwd` to see where you are and `cd` to move.

**"Permission denied"**: You might need to ask your dad for help with permissions.

**Python version issues**: Make sure you're using `python3` not just `python`.

**Virtual environment not activating**: Make sure you're in the `coding-for-agentic-ai` folder when you run the activate command.

## Quick Reference Card

Keep this handy as you work through the lessons:

```
# Start working on the course:
cd ~/Documents/GitHub/coding-for-agentic-ai
source venv/bin/activate

# Create and run a Python file:
touch myprogram.py
code myprogram.py          # or open in your editor
python myprogram.py

# When you're done for the day:
deactivate
```

## Ready to Code?

Now you're set up and ready! Here's what to do next:

1. Make sure your virtual environment is activated (`(venv)` shows in terminal)
2. Open `lessons/01-python-basics.md`
3. Start learning Python!

**Remember**: Keep the terminal open while you work. You'll use it to run all your Python programs!

## Questions?

If you get stuck during setup:
1. Read the error message carefully
2. Try the troubleshooting section above
3. Ask your dad for help
4. Once you reach Phase 2, you can ask Warp (me!) for help

---

**Next**: Move on to `lessons/01-python-basics.md` to start learning Python! 🚀
