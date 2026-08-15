def todolist():
    tasks=[]
    while True:
        print("\n===== TO DO LIST =====")
        print("1. Create")
        print("2. Update")
        print("3. Remove")
        print("4. View")
        print("5. Exit")

        choice=int(input("Enter your choice: "))

        if choice==1:
            task=input("Enter your tast: ")
            tasks.append(task)
            print("Task added successfully!")

        elif choice==2:
            if len(tasks)==0:
                print("No task to update.")
            else:
                print("Tasks:")
                for i in range(len(tasks)):
                    print(i+1,".",tasks[i])

                index=int(input("Enter task number: ")) - 1

                if 0<=index<len(tasks):
                    new_task=input("Enter new task: ")
                    tasks[index]=new_task
                    print("Task updated successfully!")
                else:
                    print("Invalid task number.")

        elif choice==3:
            if len(tasks)==0:
                print("No task to remove.")
            else:
                print("Tasks:") 
                for i in range(len(tasks)):
                    print(i+1,".",tasks[i])

                index=int(input("Enter task number to remove: "))-1

                if 0<=index<len(tasks):
                    tasks.pop(index)
                    print("Task removed successfully!")
                else:  
                    print("Invalid task number.")

        elif choice==4:
            if len(tasks)==0:
                print("No task available.")
            else:
                print("Tasks:")
                for i in range(len(tasks)):
                    print(i+1,".",tasks[i])

        elif choice==5:
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

todolist()



                




