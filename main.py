

tasks = []

print("=" * 30)
print(" MY TO-DO App")
print("=" * 30)

print("1 . Add task")
print("2 . view task")
print("3 . exit")

choice = input("enter your choice: ")


if choice == "1":
    task = input("Enter your task: ")
    tasks.append(task)
    print("Task added successfully!")

elif choice == "2":
    print("Your Tasks:")

    if len(tasks) == 0:
        print("No tasks found.")
    else:
        for task in tasks:
            print(task)


elif choice == "3":
 print("goodbye!")

else:
 print("invalid choice.")

