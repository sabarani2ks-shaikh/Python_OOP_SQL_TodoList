# read tasks from list and return to file
# create file
#from todolist import new_tasks


def load_task():
    try:
        with open("todo.txt", "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []  # if file not found then make an empty list

 #write input task to file
def save_task(task_list):
    # write in file again
    with open("todo.txt", "w") as file:
        file.writelines(task_list)  # overwrite the file with updated list

 #add new task to list
def add_task(tasks_list):
    add_tasks = input("Enter new tasks: ")
    tasks_list.append(add_tasks)
    return tasks_list

#delete function
def delete_task(tasks_list):
    #show list with numbers
    print("\n--- List of Tasks---")

    for index,task in enumerate(tasks_list):

        # enumates give index number and tasks, 1 for increase index value from 0 for printing
        print(f"{index+1}. {task.strip()}")
    #strip removes \n
        print("-------------------------\n")

    #take number from  user
    try:
        task_number = int(input("Enter task number you want to delete: "))

        #chage number in index from 1 to 0
        del tasks_list[task_number - 1]
        print(f"Task Number {task_number}deleted!")
    except (ValueError, IndexError):
        print("Invalid input enter valid number")

    #delete_tasks = input("Enter delete tasks: ")
    return tasks_list

todolist = load_task()

while True:

    user_input = input("Enter 'A' for add task, 'P' for show task, 'D' for delete task and 'Q' to exit: ")
    if user_input == "A":
       todolist= add_task(todolist)
       #take updated list
       save_task(todolist)
       #save after each adding task

    elif user_input == "P":
        print(todolist)
    elif user_input == "D":
        delete_task(todolist)
        save_task(todolist)
        # save after each adding task

    elif user_input == "Q":
        break
    else:
        print("Invalid input")
        continue




