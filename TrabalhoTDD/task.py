class Task:
    def __init__(self, name, description):
        if not name or name.strip() == "":
            raise ValueError("Nome da tarefa não pode ser vazio.")
        self.name = name
        self.description = description
        self.status = "em andamento"

    def mark_completed(self):
        if self.status == "concluída":
            raise ValueError("Tarefa já está concluída.")
        self.status = "concluída"

    def mark_in_progress(self):
        if self.status == "concluída":
            raise ValueError("Não é possível marcar como em andamento uma tarefa concluída.")
        self.status = "em andamento"

    def edit(self, new_name, new_description):
        if not new_name or new_name.strip() == "":
            raise ValueError("Nome da tarefa não pode ser vazio.")
        self.name = new_name
        self.description = new_description


class TaskManager:
    def __init__(self):
        self.tasks = {}

    def add_task(self, name, description):
        task = Task(name, description)
        self.tasks[name] = task
        return task

    def get_task(self, name):
        return self.tasks.get(name)

    def remove_task(self, name):
        if name not in self.tasks:
            raise ValueError("Tarefa inexistente.")
        del self.tasks[name]

    def edit_task(self, name, new_name, new_description):
        if name not in self.tasks:
            raise ValueError("Tarefa inexistente.")
        task = self.tasks[name]
        task.edit(new_name, new_description)
        # Atualiza a chave no dicionário se o nome mudar
        if new_name != name:
            self.tasks[new_name] = self.tasks.pop(name)
