import sqlite3
#Define connection sql

#load database function
def create_database(db_name="dbname.db"):
    try:
        with sqlite3.connect(db_name) as conn:
            cursor = conn.cursor()

        # create table
        table1_command = "create table if not exists tasks( id integer primary key, name txt not null)"
        cursor.execute(table1_command)
        conn.commit()

        print(f"Database '{db_name}' and 'users' table created successfully.")

    except sqlite3.Error as e:
        print(f"Error creating database: {e}")

#add insert values in table
#add new task to list
def add_task(db_name):
    task_name = input("Enter new task: ")

    #made connection in each function
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()

        #sql query mai '?' use kary
        sql_query = "insert into tasks (name) values(?)"

        #execute query put in seperat touple for saving sql injection
        cursor.execute(sql_query, (task_name,))
        conn.commit()
        print(f"Task '{task_name}' has been added.")

# print task
def show_tasks(db_name):
    # made connection in each function
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()

        sql_query = "select id, name from tasks"
        cursor.execute(sql_query)
        result = cursor.fetchall()
        print("\n --- to do list database---")
        if result:
            for task_id, task_name in result:
                print(f"Task {task_id}: {task_name}")
            else:
                print("No tasks added")
                print("--------\n")

# delete function
def delete_task(db_name):
    task_id = int(input("Enter task id: "))
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        sql_query = "delete from tasks where id = ?"
        cursor.execute(sql_query, (task_id,))
        conn.commit()

# Call the function to create the database
create_database("todolist.db")

add_task("todolist.db")
show_tasks("todolist.db")
delete_task("todolist.db")







