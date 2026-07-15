
tasks = []

while True:
    print("\n" + "=" * 30)
    print("      MY TO-DO APP")
    print("=" * 30)

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("✅ Task added successfully!")

    elif choice == "2":
        print("\nYour Tasks:")

        if len(tasks) == 0:
            print("No tasks found.")
        else:
            for task in tasks:
                print("-", task)
    elif choice == "3":
        print("your tasks:") 
        for index, task in enumerate(tasks, start=1):
         print(f"{index}. {task}")
        delete_number = int(input("Enter the task number to delete: "))
        if delete_number >=1 and delete_number<=len(tasks):
            tasks.pop(delete_number-1)
            print(" Task deleted successfully!")
        else:
         print("❌ Invalid task number!")
    
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
    
    
