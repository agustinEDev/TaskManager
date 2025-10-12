import unittest
import json
import os
import sys
from unittest.mock import patch, mock_open, MagicMock
from io import StringIO

# Importar las clases a testear
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from task_manager import Task, TaskManager


class TestTask(unittest.TestCase):
    """Tests para la clase Task"""
    
    def test_task_creation(self):
        """Test crear una tarea nueva"""
        task = Task(1, "Comprar leche")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Comprar leche")
        self.assertFalse(task.completed)
    
    def test_task_creation_with_completed(self):
        """Test crear una tarea con estado completado"""
        task = Task(2, "Estudiar Python", completed=True)
        self.assertEqual(task.id, 2)
        self.assertEqual(task.description, "Estudiar Python")
        self.assertTrue(task.completed)
    
    def test_task_string_representation_pending(self):
        """Test representación string de tarea pendiente"""
        task = Task(1, "Comprar leche")
        expected = "[ ] #1: Comprar leche"
        self.assertEqual(str(task), expected)
    
    def test_task_string_representation_completed(self):
        """Test representación string de tarea completada"""
        task = Task(2, "Estudiar Python", completed=True)
        expected = "[✓] #2: Estudiar Python"
        self.assertEqual(str(task), expected)


class TestTaskManager(unittest.TestCase):
    """Tests para la clase TaskManager"""
    
    def setUp(self):
        """Configuración antes de cada test"""
        self.test_filename = "test_tasks.json"
        # Patchear el filename para usar archivo de test
        self.patcher = patch.object(TaskManager, 'FILENAME', self.test_filename)
        self.patcher.start()
        
        # Limpiar archivo de test si existe
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
    
    def tearDown(self):
        """Limpieza después de cada test"""
        self.patcher.stop()
        # Limpiar archivo de test
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
    
    def test_task_manager_initialization(self):
        """Test inicialización del TaskManager"""
        manager = TaskManager()
        self.assertEqual(len(manager._tasks), 0)
        self.assertEqual(manager._next_id, 1)
    
    @patch('builtins.print')
    def test_add_task(self, mock_print):
        """Test añadir una tarea"""
        manager = TaskManager()
        manager.add_task("Comprar leche")
        
        # Verificar que la tarea se añadió
        self.assertEqual(len(manager._tasks), 1)
        self.assertEqual(manager._tasks[0].description, "Comprar leche")
        self.assertEqual(manager._tasks[0].id, 1)
        self.assertFalse(manager._tasks[0].completed)
        self.assertEqual(manager._next_id, 2)
        
        # Verificar que se imprimió el mensaje
        mock_print.assert_called_with("Tarea añadida: Comprar leche")
    
    @patch('builtins.print')
    def test_add_multiple_tasks(self, mock_print):
        """Test añadir múltiples tareas"""
        manager = TaskManager()
        manager.add_task("Tarea 1")
        manager.add_task("Tarea 2")
        manager.add_task("Tarea 3")
        
        self.assertEqual(len(manager._tasks), 3)
        self.assertEqual(manager._next_id, 4)
        
        # Verificar IDs incrementales
        self.assertEqual(manager._tasks[0].id, 1)
        self.assertEqual(manager._tasks[1].id, 2)
        self.assertEqual(manager._tasks[2].id, 3)
    
    @patch('builtins.print')
    def test_list_tasks_empty(self, mock_print):
        """Test listar tareas cuando no hay ninguna"""
        manager = TaskManager()
        manager.list_tasks()
        mock_print.assert_called_with("No hay tareas.")
    
    @patch('builtins.print')
    def test_list_tasks_with_tasks(self, mock_print):
        """Test listar tareas existentes"""
        manager = TaskManager()
        manager.add_task("Tarea 1")
        manager.add_task("Tarea 2")
        
        # Reset mock para solo capturar llamadas de list_tasks
        mock_print.reset_mock()
        manager.list_tasks()
        
        # Verificar que se llamó print dos veces (una por cada tarea)
        self.assertEqual(mock_print.call_count, 2)
        
        # Verificar el contenido de las llamadas
        calls = mock_print.call_args_list
        first_call_str = str(calls[0][0][0])  # Convertir el objeto Task a string
        second_call_str = str(calls[1][0][0])
        
        self.assertEqual(first_call_str, "[ ] #1: Tarea 1")
        self.assertEqual(second_call_str, "[ ] #2: Tarea 2")
    
    @patch('builtins.print')
    def test_complete_task_success(self, mock_print):
        """Test completar una tarea existente"""
        manager = TaskManager()
        manager.add_task("Tarea de prueba")
        
        # Reset mock para capturar solo complete_task
        mock_print.reset_mock()
        manager.complete_task(1)
        
        # Verificar que la tarea se completó
        self.assertTrue(manager._tasks[0].completed)
        mock_print.assert_called_with("Tarea completada: [✓] #1: Tarea de prueba")
    
    @patch('builtins.print')
    def test_complete_task_not_found(self, mock_print):
        """Test completar una tarea que no existe"""
        manager = TaskManager()
        manager.complete_task(99)
        mock_print.assert_called_with("No se encontró la tarea con ID 99.")
    
    @patch('builtins.print')
    def test_delete_task_success(self, mock_print):
        """Test eliminar una tarea existente"""
        manager = TaskManager()
        manager.add_task("Tarea a eliminar")
        
        initial_count = len(manager._tasks)
        mock_print.reset_mock()
        manager.delete_task(1)
        
        # Verificar que la tarea se eliminó
        self.assertEqual(len(manager._tasks), initial_count - 1)
        mock_print.assert_called_with("Tarea eliminada: [ ] #1: Tarea a eliminar")
    
    @patch('builtins.print')
    def test_delete_task_not_found(self, mock_print):
        """Test eliminar una tarea que no existe"""
        manager = TaskManager()
        manager.delete_task(99)
        mock_print.assert_called_with("No se encontró la tarea con ID 99.")
    
    def test_save_and_load_tasks(self):
        """Test guardar y cargar tareas desde archivo"""
        # Crear manager y añadir tareas
        manager1 = TaskManager()
        manager1.add_task("Tarea 1")
        manager1.add_task("Tarea 2")
        manager1.complete_task(1)
        
        # Crear nuevo manager que debería cargar las tareas
        manager2 = TaskManager()
        
        # Verificar que las tareas se cargaron correctamente
        self.assertEqual(len(manager2._tasks), 2)
        self.assertEqual(manager2._tasks[0].description, "Tarea 1")
        self.assertTrue(manager2._tasks[0].completed)
        self.assertEqual(manager2._tasks[1].description, "Tarea 2")
        self.assertFalse(manager2._tasks[1].completed)
        self.assertEqual(manager2._next_id, 3)
    
    def test_load_tasks_file_not_found(self):
        """Test cargar tareas cuando no existe el archivo"""
        manager = TaskManager()
        # Debería inicializarse con lista vacía y next_id = 1
        self.assertEqual(len(manager._tasks), 0)
        self.assertEqual(manager._next_id, 1)
    
    @patch('builtins.print')
    def test_save_tasks_error(self, mock_print):
        """Test manejo de errores al guardar tareas"""
        manager = TaskManager()
        manager.add_task("Tarea de prueba")
        
        # Reset mock para capturar solo el error de save_tasks
        mock_print.reset_mock()
        
        # Simular error al abrir archivo
        with patch('builtins.open', side_effect=PermissionError("Permiso denegado")):
            manager.save_tasks()
        
        # Verificar que se imprime el mensaje de error
        mock_print.assert_called_with("Error al guardar las tareas: Permiso denegado")
    
    def test_task_workflow_integration(self):
        """Test completo del flujo de trabajo"""
        manager = TaskManager()
        
        # Añadir tareas
        manager.add_task("Comprar leche")
        manager.add_task("Estudiar Python")
        manager.add_task("Hacer ejercicio")
        
        # Completar una tarea
        manager.complete_task(2)
        
        # Eliminar una tarea
        manager.delete_task(3)
        
        # Verificar estado final
        self.assertEqual(len(manager._tasks), 2)
        self.assertFalse(manager._tasks[0].completed)  # Comprar leche
        self.assertTrue(manager._tasks[1].completed)   # Estudiar Python
        
        # Verificar que las descripciones son correctas
        descriptions = [task.description for task in manager._tasks]
        self.assertIn("Comprar leche", descriptions)
        self.assertIn("Estudiar Python", descriptions)
        self.assertNotIn("Hacer ejercicio", descriptions)


if __name__ == '__main__':
    unittest.main(verbosity=2)