import sqlite3
#Define connection sql

class  ToDoManager:
    def __init__(self, db_name):
        self.db_name = db_name
        self.con = sqlite3.connect(self.db_name)
        self.cursor = self.con.cursor()

        #self.create_table()

    def create_table(self):
        self.cursor.execute("""create table if not exists tasks( id integer primary key, name txt not null)""")
        self.con.commit()

    def add_task(self,task_name):

        self.cursor.execute("""insert into tasks (name) values(?)""", (task_name,))
        print(f"Task '{task_name}' has been added.")

    # print task
    def show_tasks(self,result):
    # made connection in each function
        self.cursor.execute("""select id, name from tasks""")
        result = self.cursor.fetchall()
        print("\n --- to do list database---")
        if result:
            for task_id, task_name in result:
                print(f"Task {task_id}: {task_name}")
            else:
                print("No tasks added")
                print("--------\n")
        self.con.commit()


        # delete function
    def delete_task(self,task_id):

        self.cursor.execute("""delete from tasks where id = ?""", (task_id,))
        self.con.commit()

# Call the function to create the database
tolist= ToDoManager("todolist.db")
tolist.create_table()

while True:

    user_input = input("Enter 'A' for add task, 'P' for show task, 'D' for delete task and 'Q' to exit: ")
    if user_input == "A":
        tolist.add_task(input("Enter task name: "))
    elif user_input == "P":
        tolist.show_tasks(tolist.show_tasks)
    elif user_input == "D":
        tolist.delete_task(input("Enter task id: "))
    elif user_input == "Q":
        break
    else:
        print("Invalid input")
        continue

















