class Task:
    def __init__(self, name, description):
        if not name or not name.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        self.name = name
        self.description = description
        self.status = "em andamento" 

class TodoList:
    def __init__(self):
        self.tasks = []

    def find_task(self, name):
        for task in self.tasks:
            if task.name == name:
                return task
        return None

    def add_task(self, name, description):
        if self.find_task(name):
            raise ValueError("Uma tarefa com este nome já existe.")
        task = Task(name, description)
        self.tasks.append(task)

    def mark_as_completed(self, name):
        task = self.find_task(name)
        if not task:
            raise ValueError("Tarefa não encontrada.")
        if task.status == "concluída":
            return False 
        task.status = "concluída"
        return True

    def mark_as_in_progress(self, name):
        task = self.find_task(name)
        if not task:
            raise ValueError("Tarefa não encontrada.")
        if task.status == "concluída":
            raise ValueError("Não é possível marcar como 'em andamento' uma tarefa já concluída.")
        task.status = "em andamento"

    def edit_task(self, old_name, new_name, new_description):
        task = self.find_task(old_name)
        if not task:
            raise ValueError("Tarefa a ser editada não foi encontrada.")
        task.name = new_name
        task.description = new_description

    def delete_task(self, name):
        task = self.find_task(name)
        if not task:
            raise ValueError("Tarefa não encontrada.")
        self.tasks.remove(task)