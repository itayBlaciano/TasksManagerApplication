
import os

# format: priority|to do|DD.MM.YYYY

FILENAME = "todo.txt"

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
        choice = int(input())

        if choice == 1:
            printTasks(tasks)

        elif choice == 2:
            addTask()
            tasks = loadTasks()

        elif choice == 3:
            deleteTask()
            tasks = loadTasks()

        elif choice == 4:
            deleteAllTasks()
            tasks = loadTasks()

        elif choice == 5:
            print("Bye!\n")
            break

        else:
            print("Invalid choice!")


def printMenu():

    print("Choose what to do:\n1.Print tasks\n2.Add task\n3.Delete task\n4.Delete all tasks\n5.Exit\n")

def loadTasks():

    tasks = []

    with open(FILENAME, "a+") as file:
        file.seek(0)

        for line in file:
            parts = line.strip().split("|")

            if len(parts) != 3:
                continue

            task = {
                "priority": int(parts[0]),
                "todo": parts[1],
                "date": parts[2]
            }

            tasks.append(task)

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
                    print(f"  - {task['todo']} | Due: {task['date']}")
        print()
    else:
        print("File is empty!\n")

def addTask():
    print("What is your task?")
    task = input()

    print("What is the priority of the task? (1-5)")
    priority = int(input())

    while priority < 1 or priority > 5:
        print("Invalid priority! Enter a number between 1-5")
        priority = int(input())

    print("When is the task due? (DD.MM.YYYY)")
    date = input()

    newTask = {
        "priority": priority,
        "todo": task,
        "date": date
    }

    with open(FILENAME, "a") as file:
        file.write(f"{newTask['priority']}|{newTask['todo']}|{newTask['date']}\n")

def deleteTask():

    fileDeleted = -1
    taskExist = -1

    while (fileDeleted == -1):
        taskExist = -1

        while (taskExist == -1):
            print("What is the name of the task? (write X to return back)")
            taskName = input()

            if(taskName == "X" or taskName == "x"):
                fileDeleted = 0
                return fileDeleted
            
            #reading the lines
            with open(FILENAME, "r") as file:
                lines = file.readlines()

            for line in lines:
                parts = line.strip().split("|")

                if (len(parts) == 3 and parts[1] == taskName): #check if task found
                    taskExist = 1
                    break

            if taskExist == -1:
                print(f"ERROR: {taskName} does not exist!")

        print(f"""Are you sure you want to delete "{taskName}"?""")
        choice = input().lower()

        if choice == "yes":
            with open(FILENAME, "w") as file:
                for line in lines:
                    parts = line.strip().split("|")

                    if len(parts) == 3 and parts[1] != taskName: #write the file again BUT with out that specific task
                        file.write(line)

            print(f"{taskName} was deleted!\n")
            fileDeleted = 1

        elif choice == "no":
            print(f"{taskName} was not deleted!\n")
            fileDeleted = 0

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')

    return fileDeleted

def deleteAllTasks():

    while True:
        print("Are you sure you want to delete all your tasks?")
        choice = input().lower()

        if choice == "yes":

            with open(FILENAME, "w") as file: #opening as "w" already deletes the data that was before
                pass

            print("All tasks were deleted!\n")
            break

        elif choice == "no":
            print("Tasks were not deleted!\n")
            break

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')

if __name__ == "__main__":
    main()
