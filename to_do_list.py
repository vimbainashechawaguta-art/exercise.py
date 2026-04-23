

while True :  
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark task as completed ")
    print("5. Exit")

    choice= int(input("Enter option: ")) 

    if choice == 1:
        a = open("tasks.txt", "a")
        task = input("Enter your task: ")
        a.write(task + "\n")
        a.close()
        print("Task added")

        option = input("Return to menu? (yes/no): ").lower()
        if option == "yes":
            continue
        else:
            break


    elif choice == 2:
        a = open("tasks.txt", "r")
        num = 1

        for line in a.readlines():
            print(f"{num}. {line.strip()}")
            num += 1

        a.close()

        option = input("Return to menu? (yes/no): ").lower()
        if option== "yes":
            continue
        else:
            break


    elif choice == 3:
        b = int(input("Enter task number to remove: "))

        a = open("tasks.txt", "r")
        lines = a.readlines()
        a.close()

        a = open("tasks.txt", "w")

        num = 1
        for line in lines:
            if num != b:
                a.write(line)
            num += 1

        a.close()
        print("Task removed =")

        option= input("Return to menu? (yes/no): ").lower()
        if option == "yes":
            continue
        else:
            break

    
    elif choice== 4:
        b = int(input("Enter task number to mark as complete: "))

        file = open("tasks.txt", "r")
        lines = file.readlines()
        file.close()

        file = open("lists.txt", "w")

        num = 1
        for line in lines:
            task = line.strip()

            if num == b:
                file.write(task + " [DONE]\n")
            else:
                file.write(task + "\n")

            num += 1

        file.close()
        print("Task marked as completed!")

        option= input("Return to menu? (yes/no): ").lower()
        if option == "yes":
            continue
        else:
            break
    elif choice==5:
        exit()


    else:
        print("Invalid input")