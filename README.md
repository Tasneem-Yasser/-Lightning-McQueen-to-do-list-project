#  Lightning McQueen's To-Do List

## Project Description

Lightning McQueen's To-Do List is a simple command-line application built with Python. It helps users organize their daily tasks by adding, viewing, completing, and removing tasks through an interactive menu.

## Features

- Add a new task.
- View all tasks.
- Mark a task as completed.
- Remove a task.
- Quit the program.

## Requirements

- Python 3.x
- No external libraries are required.

## How to Run

1. Download the project files.
2. Open a terminal in the project folder.
3. Run the program:

```bash
python main.py
```
## Example

```
LIGHTNING MCQUEEN'S TO-DO LIST

Gotta get ready for the big race! Here's what's on deck.

1. Add a task
2. View my to-do list
3. Mark a task as done
4. Remove a task
5. Quit

What's the move, champ? 1
Enter a new task: Get new tires from Luigi
"Get new tires from Luigi" added done.
```
## Challenges

One challenge was keeping track of whether each task was completed or not. I solved this by storing each task as a dictionary with two values: the task name and its completion status (`done`), which made it easy to update and display the status.
