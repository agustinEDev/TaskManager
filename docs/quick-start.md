# 🚀 Guía de Inicio Rápido

## ⚡ Instalación en 3 Pasos

### 1️⃣ Clonar y Navegar
```bash
git clone https://github.com/agustinEDev/TaskManager.git
cd TaskManager
```

### 2️⃣ Configurar Entorno
```bash
python3 -m venv .my_venv_tm
source .my_venv_tm/bin/activate
pip install -r requirements.txt
```

### 3️⃣ Ejecutar
```bash
python3 main.py
```

## 🎯 Primeros Pasos

1. **Añadir tu primera tarea**: Opción 1 en el menú
2. **Ver tus tareas**: Opción 2 para listar
3. **Completar tarea**: Opción 3 con el ID de la tarea
4. **Probar IA** (opcional): Configura OPENAI_API_KEY en `.env`

## 🧪 Verificar Instalación

```bash
# Ejecutar tests
python3 scripts/run_tests.py

# Verificar que la app inicia
python3 main.py
```

## ❓ ¿Problemas?

Consulta la [guía de solución de problemas](troubleshooting.md).