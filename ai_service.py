"""
AI Service Module - Integración con OpenAI para descomposición inteligente de tareas

Este módulo proporciona funcionalidad de inteligencia artificial para analizar
tareas complejas y descomponerlas automáticamente en subtareas más simples
y accionables utilizando la API de OpenAI.

Características principales:
- Integración con OpenAI GPT-5
- Descomposición automática de tareas complejas
- Manejo robusto de errores
- Configuración mediante variables de entorno

Autor: Agustín Estévez Domínguez
Fecha: Octubre 2025
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Inicializar cliente de OpenAI con la API key desde variables de entorno
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_simple_tasks(description):
    """
    Descompone una tarea compleja en subtareas simples usando OpenAI.
    
    Esta función utiliza la API de OpenAI GPT-5 para analizar una tarea compleja
    y generar automáticamente una lista de 3-5 subtareas más específicas y accionables.
    
    Args:
        description (str): Descripción de la tarea compleja a descomponer
        
    Returns:
        list: Lista de strings con las subtareas generadas, o mensajes de error
        
    Ejemplo:
        >>> create_simple_tasks("Organizar una fiesta de cumpleaños")
        ['Hacer lista de invitados', 'Comprar decoraciones', 'Preparar comida', ...]
    """
    
    # Verificar que la API key esté configurada
    if not client.api_key:
        return ["Error: La API key de OpenAI no está configurada."]
    
    try:

        # Crear prompt estructurado para la descomposición de tareas
        prompt = f"""Desglosa la siguiente tarea compleja en una lista de 3 a 5 subtareas simples y accionables.

        Tarea: {description}

        Formato de respuesta:
        - Subtarea 1
        - Subtarea 2
        - Subtarea 3
        - etc.
        
        Responde solo con la lista de subtareas, una por línea, empezando cada línea con un guion y un espacio."""
        
        # Configurar parámetros para la llamada a la API de OpenAI
        params = {
            "model": "gpt-5",  # Modelo de IA más avanzado disponible
            "messages": [
                {
                    "role": "system", 
                    "content": "Eres un experto en gestión de tareas que ayuda a dividir tareas complejas en subtareas simples y accionables."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            "max_completion_tokens": 300,    # Limitar la longitud de la respuesta
            "verbosity": "medium",           # Nivel de detalle en la respuesta
            "reasoning_effort": "minimal"    # Esfuerzo de razonamiento optimizado
        }
        
        # Realizar llamada a la API de OpenAI
        response = client.chat.completions.create(**params)
        
        # Extraer el contenido de texto de la respuesta
        content = response.choices[0].message.content.strip()
        subtasks = []
        
        # Procesar la respuesta línea por línea para extraer subtareas
        for line in content.split("\n"):
            # Buscar líneas que empiecen con "- " (formato de lista)
            if line and line.startswith("- "):
                # Extraer la subtarea eliminando el prefijo "- "
                subtask = line[2:].strip()
                if subtask:  # Solo añadir subtareas no vacías
                    subtasks.append(subtask)
        
        # Retornar las subtareas o mensaje de error si no se generaron
        return subtasks if subtasks else ["Error: No se han generado subtareas."]

    except Exception as e:
        # Manejo de errores: imprimir error para debugging y retornar mensaje amigable
        print(f"Error al generar subtareas: {e}")
        return ["Error: No se ha podido conectar con el servicio de OpenAI."]