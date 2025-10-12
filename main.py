from task_manager import TaskManager

def print_menu():
    print("\n--- Gestor de Tareas inteligente ---")
    print("1. Añadir tarea")
    print("2. Listar tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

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
                    manager.list_tasks()
                case 3:
                    task_id = input("ID de la tarea a completar: ")
                    manager.complete_task(task_id)
                case 4:
                    task_id = input("ID de la tarea a eliminar: ")
                    manager.delete_task(task_id)
                case 5:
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