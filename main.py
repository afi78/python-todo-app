
import os

tasks = []
            

# Path to tasks.txt (same folder as main.py)
tasks_file = os.path.join(os.path.dirname(__file__), "tasks.txt")

# Create tasks.txt if it doesn't exist
if not os.path.exists(tasks_file):
    open(tasks_file, "w").close()

# Load tasks from the file
file = open(tasks_file, "r")

for line in file:
    tasks.append(line.strip())

file.close()

def view_tasks():
    print("\nyour tasks: ")

    if len(tasks)==0:
        print("no task found.")

    else:
        for index,task in enumerate(tasks,start=1):
            print(f'{index}. {task}')

while True:
    print("\n" + "=" * 30)
    print("      MY TO-DO APP")
    print("=" * 30)

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. update task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)

        file = open(tasks_file, "a")
        file.write(task + "\n")
        file.close()

        print(" Task added successfully!")

    # View Tasks
    elif choice == "2":
        print("\nYour Tasks:")

        if len(tasks) == 0:
            print("No tasks found.")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    # Delete Task
    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks found.")

        else:
            print("\nYour Tasks:")

            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            delete_number = int(input("Enter the task number to delete: "))

            if delete_number >= 1 and delete_number <= len(tasks):

                tasks.pop(delete_number - 1)

                # Rewrite the file
                file = open(tasks_file, "w")

                for task in tasks:
                    file.write(task + "\n")

                file.close()

                print("Task deleted successfully!")

            else:
                print("Invalid task number!")
    
    elif choice == "4":
                 
        print("\nYour Tasks:")

        
        if len(tasks) == 0:
            print("No tasks found.")

        else:
           for index, task in enumerate(tasks, start=1):
             print(f"{index}. {task}")

        
           edit_num = int(input("Enter the task number to edit: "))  

        if edit_num>=  1 and edit_num <= len(tasks):
         
         new_task = input("enter the new task:")

         tasks[edit_num -1] = new_task

         file = open(tasks_file , "w")

        for task in tasks:
             
             file.write(task +"\n")

        file.close()    

        print("task added successfully")
    # Exit
    elif choice == "5":
     print("Goodbye!")
     break

    # Invalid Choice
    else:
     print(" Invalid choice!")
