
from datetime import datetime, date, time, timezone
import json

class Task:
    def __init__(self,id : int, task_data=None):
        self.__task = task_data.copy() if task_data is not None else {}
        self.__id = id

    def start_task(self,title : str,description : str = " ", status : str= "todo"):

        now = datetime.now()
        time = now.strftime("%Y-%m-%d %H:%M:%S")


        self.__task["title"] = title
        self.__task["id"] = self.__id
        self.__task["description"] = description
        self.__task["status"] =  status
        self.__task["createdAt"] = time
        self.__task["updatedAt"] = time

        

    def get_task(self):
        return self.__task






class TaskManager:
    def __init__(self):
        self.__task_manager = []
        self.__next_id = 1


    def add_task(self, name : str, description = " ", status = "todo"):
        task = Task( self.__next_id)
        task.start_task(name , description, status)
        self.__task_manager.append(task)
        self.__next_id += 1
        
    def load_tasks(self,tasks):
        self.__task_manager = [Task(task["id"], task) for task in tasks]
        self.__next_id = max((task["id"] for task in tasks), default=0) + 1

    def return_tasks(self):
        list = []
        for item in self.__task_manager:
            task = item.get_task()
            list.append(task)
        return list





class filehandler:
    def __init__(self,file_path):
        self.__path = file_path

    def save_json(self,file):
        with open(self.__path, "w", encoding="utf-8") as f:
            json.dump(file, f, indent=4, ensure_ascii=False)

    def load_json(self) -> list:
        with open(self.__path, mode="r", encoding="utf-8") as file:
            data = json.load(file)        
        return data



class application():
    def __init__(self):
        self.__taskManager = TaskManager()
        self.__fileManager = filehandler("data.json")

    def help(self):
        print("0 Exit")
        print("1 Add Task")
        print("2 Show Tasks")


    def add_task(self):
        task_name = input("Add your task: ")
        description = input("Add task description: ")
        self.__taskManager.add_task(task_name,description)

    def save_file(self):
        tasks = self.__taskManager.return_tasks()
        self.__fileManager.save_json(tasks)

    def load_file(self):
        tasks = self.__fileManager.load_json()
        self.__taskManager.load_tasks(tasks)


    def excute(self):
        self.load_file()
        while True:
            self.help()
            choice = input("Action : ")

            if choice == "0":
                self.save_file()
                break
            elif choice == "1":
                self.add_task()
                


app = application()
app.excute()

#testing


# Fee = TaskManager()
# Fee.add_task("gugugar")
# Fee.add_task("gugugar2")
# Fee.add_task("P")

# Fee1 = Fee.return_tasks()

# file = filehandler("data.json")
# file.save_json(Fee1)
# print(file.load_json())





# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(Fee1, f, indent=4, ensure_ascii=False)



# file_path = "data.json"

# # Open and load JSON data
# with open(file_path, mode="r", encoding="utf-8") as file:
#     data = json.load(file)

# # Print the loaded data
# print(data)