
import os
import subprocess
import datetime as dt

# format: priority|task name|DD.MM.YYYY|IsCompleted(default = 0)

FILENAME = "tasks.txt"
NUM_OF_ARGUMENTS = 4

priorityDict = {
    5: "TO DO FAST",
    4: "Important",
    3: "Do after important's stuff",
    2: "Could wait some time",
    1: "Just dont forget those"
}


def main():

    if os.path.exists(FILENAME): #check for toDo.txt
        print("Found file\n")
    else:
        print("File not found!\nCreating new file\n")

    tasks = loadTasks()
    choice = 0

    while True:     #main loop
        printMenu()

        try:
            choice = int(input("Choose an option: "))

        except ValueError:  
            print("Invalid choice!\n")
            continue

        clearConsole()

        if choice == 1: #print tasks
            showTasks(tasks)

        elif choice == 2: #add task
            addTaskMenu()
            tasks = loadTasks()

        elif choice == 3: #edit one specific task (only edits task's priority and date)
            editTaskMenu()
            tasks = loadTasks()

        elif choice == 4: #delete one specific task
            deleteTaskMenu()
            tasks = loadTasks()

        elif choice == 5: #delete all tasks in file
            deleteAllTasksMenu()
            tasks = loadTasks()

        elif choice == 6: #set one specific task as completed
            markTaskAsCompletedMenu()
            tasks = loadTasks()

        elif choice == 7: #prints the tasks that their dates passed
            showOverdueTasks(tasks)

        elif choice == 8: #prints the tasks that their dates are the todays date
            showTodaysTasks(tasks)

        elif choice == 9: #exit
            print("Bye!")
            input()
            break

        else:
            print("Invalid choice!\n")



def clearConsole():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def printMenu():

    print("""========== TASKS MANAGER ==========

1. Show tasks
2. Add task
3. Edit task
4. Delete task
5. Delete all tasks
6. Mark task as completed
7. Show overdue tasks
8. Show today's tasks
9. Exit
""")


def loadTasks():

    tasks = []

    try:
        with open(FILENAME, "a+") as file:
            file.seek(0)

            #read the lines in the file
            for line in file:
                parts = line.strip().split("|")

                if len(parts) != NUM_OF_ARGUMENTS:
                    continue

                try:
                    dt.datetime.strptime(parts[2], "%d.%m.%Y")

                    task = {
                        "priority": int(parts[0]),
                        "taskName": parts[1],
                        "date": parts[2],
                        "isCompleted": int(parts[3])
                    }

                except ValueError:
                    continue

                tasks.append(task)

    except OSError:
        print(f"ERROR: Could not open {FILENAME}!\n")

    return tasks


def showTasks(tasks):
    priority1 = []
    priority2 = []
    priority3 = []
    priority4 = []
    priority5 = []

    #reading the tasks and sorts it by priority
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

        #print the tasks
        for i in range(len(priorityLists)):
            if priorityLists[i]:
                print(f"\n========== {5-i} - {priorityDict[5-i]} ==========")

                number = 1

                for task in priorityLists[i]:
                    print(f"{number} - {task['taskName']} | Due: {task['date']} | Is completed: {bool(task['isCompleted'])}")
                    number += 1
        print()
    else:
        print("File is empty!\n")


def addTaskMenu():
    print("What is your task?")
    task = input()

    while "|" in task: #while loop for "task" input
        print("ERROR: Task cannot contain '|'. Please try again!")
        task = input()


    print("What is the priority of the task? (1-5)")

    while True: #while loop for "priorty" input
        try:
            priority = int(input())
        except ValueError:
            print("ERROR: Invalid priority! Enter a number between 1-5")
            continue

        if(priority > 5 or priority < 1):
            print("ERROR: Invalid priority! Enter a number between 1-5")
            continue
        else:
            break


    while True: #while loop for "date" input
        print("When is the task due? (DD.MM.YYYY)")
        dateStr = input()

        try:
            taskDate = dt.datetime.strptime(dateStr, "%d.%m.%Y")
            dateStr = taskDate.strftime("%d.%m.%Y")
            break

        except ValueError:
            print("ERROR: date is invalid!\n")


    print()

    newTask = {
        "priority": priority,
        "taskName": task,
        "date": dateStr,
        "isCompleted": 0 #0 - false
    }

    addTask(newTask)


def addTask(newTask):

    try:
        with open(FILENAME, "a") as file:
            file.write(f"{newTask['priority']}|{newTask['taskName']}|{newTask['date']}|{newTask['isCompleted']}\n")

    except OSError:
        print(f"ERROR: Could not write to {FILENAME}!\n")


def deleteTaskMenu():

    tasks = loadTasks()

    if not(tasks): #if tasks is empty -> file is empty
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return

    while True: #while loop for "task" input
        print("What is the name of the task? (write X to return back)")
        taskName = input()

        #if the user wants to exit the delete menu
        if taskName.lower() == "x":
            return

        taskExist = False

        #check if task exists
        for task in tasks:
            if task["taskName"] == taskName:
                taskExist = True
                break

        if not taskExist:
            print(f"ERROR: {taskName} does not exist!\n")
            continue

        
        print(f"""Are you sure you want to delete "{taskName}"?""")
        choice = input().lower()

        if choice == "yes":
            deleteTask(taskName)
            return

        elif choice == "no":
            print(f"{taskName} was not deleted!\n")
            return

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')


def deleteTask(taskName):

    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()

        with open(FILENAME, "w") as file:
            for line in lines:
                parts = line.strip().split("|")

                if len(parts) == NUM_OF_ARGUMENTS and parts[1] != taskName:
                    file.write(line)

        print(f"{taskName} was deleted!\n")

    except OSError:
        print(f"ERROR: Could not access {FILENAME}!\n")


def deleteAllTasksMenu():

    tasks = loadTasks()

    if not(tasks):  #if tasks is empty -> file is empty
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return

    while True:     #while loop for the "choice" input
        print("Are you sure you want to delete all your tasks?")
        choice = input().lower()

        if choice == "yes":
            deleteAllTasks()
            return

        elif choice == "no":
            print("Tasks were not deleted!\n")
            return

        else:
            print('ERROR: Invalid choice! (use "yes" or "no")\n')


def deleteAllTasks():

    try:
        with open(FILENAME, "w") as file: #opening as "w" already deletes the data that was before
            pass

        print("All tasks were deleted!\n")

    except OSError:
        print(f"ERROR: Could not write to {FILENAME}!\n")


def markTaskAsCompletedMenu():

    tasks = loadTasks()

    if not(tasks):
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return

    while True: #while loop for "task" name input
        print("What is the name of the task? (write X to return back)")
        taskName = input()

        #if the user want to exit
        if taskName.lower() == "x":
            return

        taskExist = False

        #check if the files exist
        for task in tasks:
            if task["taskName"] == taskName:
                taskExist = True
                break

        if not taskExist:
            print(f"ERROR: {taskName} does not exist!\n")
            continue


        while True:     #while loop for the "choice" input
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

        markTaskAsCompleted(taskName, newStatus)
        return


def markTaskAsCompleted(taskName, newStatus):

    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()

        with open(FILENAME, "w") as file:
            for line in lines:
                parts = line.strip().split("|")

                if len(parts) == NUM_OF_ARGUMENTS and parts[1] == taskName:
                    parts[3] = str(newStatus)
                    line = "|".join(parts) + "\n"

                file.write(line)

        print(f'"{taskName}" status was updated!\n')

    except OSError:
        print(f"ERROR: Could not access {FILENAME}!\n")


def editTaskMenu():

    tasks = loadTasks()

    if not(tasks): #if tasks is empty -> file is empty
        print(f"""ERROR: "{FILENAME}" is empty!\n""")
        return

    while True: #while loop for "task" input
        print("What is the name of the task? (write X to return back)")
        taskName = input()

        #if the user wants to exit the delete menu
        if taskName.lower() == "x":
            return

        taskExist = False

        #check if task exists
        for task in tasks:
            if task["taskName"] == taskName:
                taskExist = True
                break

        if not taskExist:
            print(f"ERROR: {taskName} does not exist!\n")
            continue


        
        #check what does the user want to edit
        editChoice = ""
        newData = ""

        print("What would you like to edit?")
        editChoice = input().lower()

        if(editChoice.lower() == "priority"): #if the user want to change the task's priority
            print("What is the new priority of the task? (1-5)")

            while True: #while loop for "priorty" input
                try:
                    newData = int(input())

                except ValueError:
                    print("ERROR: Invalid priority! Enter a number between 1-5")
                    continue
            
                if(newData > 5 or newData < 1):
                    print("ERROR: Invalid priority! Enter a number between 1-5")
                    continue
                else:
                    break

        
        elif(editChoice.lower() == "date"): #if the user want to change the task's date
            while True: #while loop for "date" input
                print("When is the new task due? (DD.MM.YYYY)")
                newData = input()

                try:
                    taskDate = dt.datetime.strptime(newData, "%d.%m.%Y")
                    newData = taskDate.strftime("%d.%m.%Y")
                    break

                except ValueError:
                    print("ERROR: date is invalid!\n")
        else:
            print('ERROR: Invalid choice! (use "priority" or "date")\n')
            continue

        break #break for outer loop

    editTask(taskName, editChoice, newData)
        

def editTask(taskName, editChoice, newData):

    editChoiceIndex = -1

    if(editChoice == "priority"):
        editChoiceIndex = 0

    elif(editChoice == "date"):
        editChoiceIndex = 2

    
    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()

        with open(FILENAME, "w") as file:
            for line in lines:
                parts = line.strip().split("|")

                if(len(parts) == NUM_OF_ARGUMENTS and parts[1] == taskName):
                    parts[editChoiceIndex] = str(newData)
                    line = "|".join(parts) + "\n"
                    
                file.write(line)

                
        print(f""""{taskName}"'s {editChoice} was changed!\n""")

    except OSError:
        print(f"ERROR: Could not access {FILENAME}!\n")


def showOverdueTasks(tasks):

    if tasks != []:

        todaysDate = dt.date.today()
        overdueTaskFound = False

        for task in tasks:
            taskDate = dt.datetime.strptime(task["date"], "%d.%m.%Y").date()


            if(taskDate < todaysDate and task["isCompleted"] == False):
                overdueTaskFound = True
                break

        if(overdueTaskFound == True):
            print(f"\n========== overdue tasks ==========")

            number = 1;

            for task in tasks:
                taskDate = dt.datetime.strptime(task["date"], "%d.%m.%Y").date()

                if(taskDate < todaysDate and task["isCompleted"] == False):
                    print(f"{number} - {task['taskName']} | Due: {task['date']} | Is completed: {bool(task['isCompleted'])}")
                    number += 1

        elif(overdueTaskFound == False):
            print("You have no overdue task!")
        
        print()

    else:
        print("File is empty!\n")
    

def showTodaysTasks(tasks):

    if tasks != []:

        todaysDate = dt.date.today()
        todayTaskFound = False

        for task in tasks:
            taskDate = dt.datetime.strptime(task["date"], "%d.%m.%Y").date()
        
            if(taskDate == todaysDate and task["isCompleted"] == False):
                todayTaskFound = True
                break

        if(todayTaskFound == True):
            print(f"\n========== Today's tasks ==========")

            number = 1;

            for task in tasks:
                taskDate = dt.datetime.strptime(task["date"], "%d.%m.%Y").date()

                if(taskDate == todaysDate and task["isCompleted"] == False):
                    print(f"{number} - {task['taskName']} | Due: {task['date']} | Is completed: {bool(task['isCompleted'])}")
                    number += 1

        elif(todayTaskFound == False):
            print("You have no task for today's date!")
        
        print()

    else:
        print("File is empty!\n")
    

if __name__ == "__main__":
    main()
