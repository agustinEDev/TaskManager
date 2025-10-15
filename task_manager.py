import json

class Task:
    
    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed
        
    def __str__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] #{self.id}: {self.description}"
    
class TaskManager:
    
    FILENAME = "tasks.json"
    
    def __init__(self):
        self._tasks = []
        self._next_id = 1
        self.load_tasks()
        
    def add_task(self, description):
        if not description or not description.strip():
            print("Error: La descripción no puede estar vacía")
            return
        task = Task(self._next_id, description)
        self._tasks.append(task)
        self._next_id += 1
        print(f"Tarea añadida: {description}")
        self.save_tasks()
    
    def list_tasks(self):
        if not self._tasks:
            print("No hay tareas.")
        else:
            for task in self._tasks:
                print(task)
    
    def complete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                task.completed = True
                print(f"Tarea completada: {task}")
                self.save_tasks()
                return
        print(f"No se encontró la tarea con ID {id}.")
    
    def delete_task(self, id):
        original_length = len(self._tasks)
        self._tasks = [t for t in self._tasks if t.id != id]
        
        if len(self._tasks) < original_length:
            self.save_tasks()
            print(f"Tarea {id} eliminada exitosamente")
        else:
            print(f"No se encontró la tarea con ID {id}")

    def load_tasks(self):
        try:
            with open(self.FILENAME, 'r') as file:
                data=json.load(file)
                self._tasks = [Task(item['id'], item['description'], item['completed']) for item in data]
                if self._tasks:
                    self._next_id = self._tasks[-1].id + 1
                else:
                    self._next_id = 1
        except (FileNotFoundError, json.JSONDecodeError) as e:
            self._tasks = []
            self._next_id = 1
            print(f"Iniciando con lista vacía: {e}")
    
    def save_tasks(self):
        try:
            with open(self.FILENAME, 'w') as file:
                data = [{'id': task.id, 'description': task.description, 'completed': task.completed} for task in self._tasks]
                json.dump(data, file, indent=4)
        except Exception as e:
            print(f"Error al guardar las tareas: {e}")
    
    