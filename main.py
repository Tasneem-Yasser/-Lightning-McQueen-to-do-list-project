def add_task(tasks):

    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    print(f'"{task}" added done.\n')

def view_list(tasks):
    if len(tasks) == 0:
        print("Your list empty.\n")
        return

    print("\n TO-DO LIST ")

    x = 1
    for task in tasks:
        if task["done"]:
            statu = "Done"
        else:
            statu = "Not Done"

        print(f"{x}. {task['task']} [{statu}]")
        x += 1

    print()

def mark_done(tasks):
    if len(tasks) == 0:
        print("No tasks to mark.")
        return

    view_list(tasks)

    enter = int(input("Enter the task number: "))

    if enter >= 1 and enter <= len(tasks):
        tasks[enter - 1]["done"] = True
        print("Task marked as completed.")
    else:
        print("Wrong Number of task.")


def remove_task(tasks):
    if len(tasks) == 0:
        print("No tasks to remove.")
        return

    view_list(tasks)

    enter = int(input("Enter the task number to remove: "))

    if enter >= 1 and enter <= len(tasks):
        removed = tasks.pop(enter - 1)
        print("Task removed.")
    else:
        print("Wrong Number of task.")


tasks = []
print("          LIGHTNING MCQUEEN'S TO-DO LIST")
print("\n")
print("Gotta get ready for the big race! Here's what's on deck.")
print("\n")

while True:
    print("1. Add a task")
    print("2. View my to-do list")
    print("3. Mark a task as done")
    print("4. Remove a task")
    print("5. Quit")

    select = int(input("What's the move, champ? "))

    if select == 1:
        add_task(tasks)
    elif select == 2:
        view_list(tasks)
    elif select == 3:
        mark_done(tasks)
    elif select == 4:
        remove_task(tasks)
    elif select == 5:
        print("Goodbye!")
        break
    else:
        print("Please enter a number from 1 to 5.")