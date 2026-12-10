
import os

# format: priority|to do|DD.MM.YYYY|IsCompleted(default = 0)

FILENAME = "toDo.txt"
NUM_OF_ARGUMENTS = 4

priorityDict = {
    5: "TO DO FAST",
    4: "Important",
    3: "Do after important's stuff",
    2: "Could wait some time",
    1: "Just dont forget those"
}


def main():

    if os.path.exists(FILENAME):
        print("Found file\n")
    else:
        print("File not found!\nCreating new file\n")

    tasks = loadTasks()
    choice = 0

    while True:
        printMenu()

        try:
            choice = int(input("Choose an option: "))

        except ValueError:
            print("Invalid choice!\n")
            continue

        if choice == 1: #print tasks
            printTasks(tasks)

        elif choice == 2: #add task
            addTask()
            tasks = loadTasks()

        elif choice == 4: #delete one specific task
            deleteTask()
            tasks = loadTasks()

        elif choice == 5: #delete all tasks in file
            deleteAllTasks()
            tasks = loadTasks()

        elif choice == 6: #set one specific task as completed
            markTaskAsCompleted()
            tasks = loadTasks()

        elif choice == 9: #exit
            print("Bye!\n")
            input()
            break

        else:
            print("Invalid choice!\n")


def printMenu():

    print("""========== TODO MANAGER ==========

1. Print tasks
2. Add task
3. Edit task
4. Delete task
5. Delete all tasks
6. Mark task as completed
7. Search tasks
8. Statistics
9. Exit

=================================""")


def loadTasks():

    tasks = []

    try:
        with open(FILENAME, "a+") as file:
            file.seek(0)

            for line in file:
                parts = line.strip().split("|")

                if len(parts) != NUM_OF_ARGUMENTS:
                    continue

                try:
                    task = {
                        "priority": int(parts[0]),
                        "todo": parts[1],
                        "date": parts[2],
                        "isCompleted": int(parts[3])
                    }

                except ValueError:
                    continue

                tasks.append(task)

    except OSError:
        print(f"ERROR: Could not open {FILENAME}!")

    return tasks


def printTasks(tasks):
    priority5 = []
    priority4 = []
    priority3 = []
    priority2 = []
    priority1 = []

    for task in tasks:
        if task["priority"] == 5:
            priority5.append(task)
        elif task["priority"] == 4:
            priority4.append(task)
        elif task["priority"] == 3:
            priority3.append(task)
        elif task["priority"] == 2:
            priority2.append(task)
        elif task["priority"] == 1:
            priority1.append(task)

    priorityLists = [priority5, priority4, priority3, priority2, priority1]

    if tasks != []:
        for i in range(len(priorityLists)):
            if priorityLists[i]:
                print(f"\n========== {5-i} - {priorityDict[5-i]} ==========")

                for task in priorityLists[i]:
                    print(f"{5-i} - {task['todo']} | Due: {task['date']} | Is completed: {bool(task['isCompleted'])}")
        print()
    else:
        print("File is empty!\n")


def addTask():
    print("What is your task?")
    task = input()

    while "|" in task: #while loop for task
        print("ERROR: Task cannot contain '|'. Please try again!")
        task = input()

    print("What is the priority of the task? (1-5)")

    while True: #while loop for priorty
        try:
            priority = int(input())
        except ValueError:
            print("Invalid priority! Enter a number between 1-5")
            continue

        if 1 <= priority <= 5:
            break

        print("Invalid priority! Enter a number between 1-5")

    while True: #while loop for date
        print("When is the task due? (DD.MM.YYYY)")
        dateStr = input()

        dateList = dateStr.strip().split(".")

        if len(dateList) != 3:
            print("ERROR: data is invalid!\n")
            continue

        try:
            for i in range(0, len(dateList)):
                dateList[i] = int(dateList[i])
        except ValueError:
            print("ERROR: date is invalid!\n")
            continue

        if dateList[0] <= 0 or dateList[1] <= 0 or dateList[2] <= 0 or dateList[1] > 12 or dateList[0] > 31:
            print("ERROR: date is invalid!\n")

        else:
            break

    print()

    newTask = {
        "priority": priority,
        "todo": task,
        "date": dateStr,
        "isCompleted": 0 #0 - false
    }

    try:
        with open(FILENAME, "a") as file:
            file.write(f"{newTask['priority']}|{newTask['todo']}|{newTask['date']}|{newTask['isCompleted']}\n")

    except OSError:
        print(f"ERROR: Could not write to {FILENAME}!")


def deleteTask():

    taskDeleted = -1
    taskExist = -1

    tasks = loadTasks()

    if not(tasks):
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return taskDeleted

    while taskDeleted == -1:
        taskExist = -1

        while taskExist == -1:
            print("What is the name of the task? (write X to return back)")
            taskName = input()

            if taskName == "X" or taskName == "x":
                taskDeleted = 0
                return taskDeleted

            #reading the lines
            try:
                with open(FILENAME, "r") as file:
                    lines = file.readlines()
            except OSError:
                print(f"ERROR: Could not read {FILENAME}!")
                return taskDeleted

            for line in lines:
                parts = line.strip().split("|")

                if len(parts) == NUM_OF_ARGUMENTS and parts[1] == taskName: #check if task found
                    taskExist = 1
                    break

            if taskExist == -1:
                print(f"ERROR: {taskName} does not exist!")

        print(f"""Are you sure you want to delete "{taskName}"?""")
        choice = input().lower()

        if choice == "yes":
            try:
                with open(FILENAME, "w") as file:
                    for line in lines:
                        parts = line.strip().split("|")

                        if len(parts) == NUM_OF_ARGUMENTS and parts[1] != taskName: #write the file again BUT with out that specific task
                            file.write(line)

                print(f"{taskName} was deleted!\n")
                taskDeleted = 1

            except OSError:
                print(f"ERROR: Could not write to {FILENAME}!")
                return taskDeleted

        elif choice == "no":
            print(f"{taskName} was not deleted!\n")
            taskDeleted = 0

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')

    return taskDeleted


def deleteAllTasks():

    tasks = loadTasks()

    if not(tasks):
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return

    while True:
        print("Are you sure you want to delete all your tasks?")
        choice = input().lower()

        if choice == "yes":

            try:
                with open(FILENAME, "w") as file: #opening as "w" already deletes the data that was before
                    pass

                print("All tasks were deleted!\n")
                break

            except OSError:
                print(f"ERROR: Could not write to {FILENAME}!")
                break

        elif choice == "no":
            print("Tasks were not deleted!\n")
            break

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')


def markTaskAsCompleted():
    taskStatusChanged = -1
    taskExist = -1

    tasks = loadTasks()

    if not(tasks):
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return taskStatusChanged

    while taskStatusChanged == -1:
        taskExist = -1

        while taskExist == -1:
            print("What is the name of the task? (write X to return back)")
            taskName = input()

            if taskName == "X" or taskName == "x":
                return 0

            try:
                with open(FILENAME, "r") as file:
                    lines = file.readlines()

            except OSError:
                print(f"ERROR: Could not read {FILENAME}!\n")
                return taskStatusChanged

            for line in lines:
                parts = line.strip().split("|")

                if len(parts) == NUM_OF_ARGUMENTS and parts[1] == taskName:
                    taskExist = 1
                    break

            if taskExist == -1:
                print(f"ERROR: {taskName} does not exist!\n")

        while(True):
            print(f"""Is "{taskName}" completed? (yes/no)""")
            choice = input().lower()

            if choice == "yes":
                newStatus = 1
                break

            elif choice == "no":
                newStatus = 0
                break

            else:
                print('ERROR: Invalid choice! (use "yes" or "no")\n')

        try:
            with open(FILENAME, "w") as file:
                for line in lines:
                    parts = line.strip().split("|")

                    if len(parts) == NUM_OF_ARGUMENTS and parts[1] == taskName:
                        parts[3] = str(newStatus)
                        line = "|".join(parts) + "\n"

                    file.write(line)

            print(f"{taskName} status was updated!\n")
            taskStatusChanged = 1

        except OSError:
            print(f"ERROR: Could not write to {FILENAME}!")
            return taskStatusChanged

    return taskStatusChanged

    
    
if __name__ == "__main__":
    main()
