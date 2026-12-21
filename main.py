
"""
{
    "title" : "name",
    "completed" : True,
    "priority" : 1
}
"""

import json

class Task:
    def __init__(self):
        self.__task = {}

    def start_task(self,title : str, completed : bool= False,priortiy :int = None ):
        self.__task["title"] = title
        self.__task["completed"] = completed
        self.__task["priority"] = priortiy

    def get_task(self):
        return self.__task






class TaskManager:
    def __init__(self):
        self.__task_manager = []

    def add_task(self,task : 'Task'):
        self.__task_manager.append(task)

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

    def load_json(self) -> dict:
        with open(self.__path, mode="r", encoding="utf-8") as file:
            data = json.load(file)        
        return data



class application():
    def __init__(self):
        self.__

#testing

task1 = Task()
task1.start_task("python")
task2 = Task()
task2.start_task("GuGu gargar")
task3 = Task()
task3.start_task("NOOBBBBBB")


Fee = TaskManager()
Fee.add_task(task1)
Fee.add_task(task2)
Fee.add_task(task3)
Fee.add_task(task1)

Fee1 = Fee.return_tasks()

file = filehandler("data.json")
file.save_json(Fee1)
print(file.load_json())





# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(Fee1, f, indent=4, ensure_ascii=False)



# file_path = "data.json"

# # Open and load JSON data
# with open(file_path, mode="r", encoding="utf-8") as file:
#     data = json.load(file)

# # Print the loaded data
# print(data)