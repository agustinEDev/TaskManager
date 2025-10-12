from task_manager import TaskManager
from ai_service import create_simple_tasks

def print_menu():
    print("\n--- Gestor de Tareas inteligente ---")
    print("1. Añadir tarea")
    print("2. Añadir tarea compleja (con IA)")
    print("3. Listar tareas")
    print("4. Completar tarea")
    print("5. Eliminar tarea")
    print("6. Salir")

def main():

    manager = TaskManager()

    while True:
        print_menu()
        try:
            choice = int(input("Elige una opción: "))
        
            match choice:
                case 1:
                    description = input("Descripción de la tarea: ")
                    manager.add_task(description)
                case 2:
                    description = input("Descripción de la tarea compleja: ")
                    subtasks = create_simple_tasks(description)
                    for subtask in subtasks:
                        if not subtask.startswith("Error"):
                            manager.add_task(subtask)
                        else:
                            print(subtask)
                            break
                case 3:
                    manager.list_tasks()
                case 4:
                    task_id = input("ID de la tarea a completar: ")
                    manager.complete_task(task_id)
                case 5:
                    task_id = input("ID de la tarea a eliminar: ")
                    manager.delete_task(task_id)
                case 6:
                    print("Saliendo...")
                    break
                case _:
                    print("Opción no válida. Selecciona otra.")
        except ValueError:
            print("Error: Entrada no válida. Por favor, introduce un número.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()