import random

class Task:
    def __init__(self, name, kind):
        self.name = name

        kinds = ("daily", "weekly")
        if kind not in kinds:
            raise ValueError(f"Unknown task frequency: {kind}")
        else:
            self.kind = kind
        
        self.done = False
        self.active = True

    def complete(self):
        if not self.done:
            self.done = True
            return True
        return False
    
    def reset(self):
        self.done = False

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, kind):
        self.tasks.append(Task(name, kind))

    def get_tasks(self, kind):
        list_kind = []
        for i in self.tasks:
            if i.kind == kind:
                list_kind.append(i)
        return list_kind

    def get_open_tasks(self, kind):
        list_open = []
        list_kind = self.get_tasks(kind)
        for i in list_kind:
            if not i.done and i.active:
                list_open.append(i)
        return list_open    

    def reset_tasks(self, kind):
        reset_list = self.get_tasks(kind)
        for i in reset_list:
            i.reset()

    def choose_daily_task(self):
        list_daily = self.get_tasks("daily")

        for i in list_daily:
            i.active = False

        random.choice(list_daily).active = True

    def get_daily_task(self):
        for i in self.get_tasks("daily"):
            if i.active == True:
                return i

        
        
