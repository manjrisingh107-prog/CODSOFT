tasks = []

while True:
    
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")
        print("************************************************") 
 

    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
         print("************************************************")    
 

    elif choice == "3":
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        print("Task deleted!")
        print("************************************************") 
 

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
