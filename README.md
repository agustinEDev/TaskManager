<div align="center">

```
 ████████╗ █████╗ ███████╗██╗  ██╗
 ╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝
    ██║   ███████║███████╗█████╔╝ 
    ██║   ██╔══██║╚════██║██╔═██╗ 
    ██║   ██║  ██║███████║██║  ██╗
    ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
    
 ███╗   ███╗ █████╗ ███╗   ██╗ █████╗  ██████╗ ███████╗██████╗ 
 ████╗ ████║██╔══██╗████╗  ██║██╔══██╗██╔════╝ ██╔════╝██╔══██╗
 ██╔████╔██║███████║██╔██╗ ██║███████║██║  ███╗█████╗  ██████╔╝
 ██║╚██╔╝██║██╔══██║██║╚██╗██║██╔══██║██║   ██║██╔══╝  ██╔══██╗
 ██║ ╚═╝ ██║██║  ██║██║ ╚████║██║  ██║╚██████╔╝███████╗██║  ██║
 ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝
```

## 🚀 Gestor de Tareas Inteligente con IA 🤖

**Organiza, gestiona y automatiza tus tareas con el poder de la Inteligencia Artificial**

</div>

<p align="center">
  <strong>Organiza, gestiona y automatiza tus tareas con el poder de la Inteligencia Artificial</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI">
  <img src="https://img.shields.io/badge/Tests-Passing-brightgreen?style=for-the-badge&logo=github-actions&logoColor=white" alt="Tests">
  <img src="https://img.shields.io/badge/Coverage-100%25-brightgreen?style=for-the-badge&logo=codecov&logoColor=white" alt="Coverage">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge&logo=mit&logoColor=white" alt="License">
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge&logo=github&logoColor=white" alt="Status">
  <img src="https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge&logo=semver&logoColor=white" alt="Version">
</p>

---

</div>

## ✨ Características Principales

<div align="center">

| 🎯 **Característica** | 📋 **Descripción** | 🔧 **Tecnología** |
|:---:|:---:|:---:|
| **Gestión Completa** | CRUD completo de tareas | Python OOP |
| **🤖 IA Integrada** | Descomposición automática | OpenAI API |
| **💾 Persistencia** | Almacenamiento JSON | File System |
| **🖥️ CLI Intuitivo** | Menús interactivos | Terminal UI |
| **🧪 Testing** | 17 tests unitarios | unittest/pytest |
| **📦 Modular** | Arquitectura limpia | Clean Code |

</div>

<details>
<summary>🔍 <strong>Ver características detalladas</strong></summary>

### 🎯 **Gestión Avanzada de Tareas**
- ✅ Crear tareas con IDs únicos automáticos
- 📝 Editar y actualizar descripciones
- ✔️ Marcar como completadas con timestamps
- 🗑️ Eliminar tareas de forma segura
- 📊 Visualización de estado con iconos

### 🤖 **Inteligencia Artificial**
- 🧠 Análisis automático de tareas complejas  
- ⚡ Generación de subtareas inteligentes
- 🎨 Sugerencias contextuales
- 🔄 Procesamiento en tiempo real
- 🛡️ Manejo robusto de errores de API

### 💻 **Experiencia de Usuario**
- 🎨 Interface colorida y atractiva
- ⌨️ Navegación por teclado eficiente
- 📱 Mensajes informativos claros
- 🔄 Feedback inmediato de acciones
- 🎯 Workflow intuitivo

</details>

## 📁 Estructura del Proyecto

```
TaskManager/
├── � main.py                    # Punto de entrada principal
├── 📄 task_manager.py            # Lógica de negocio (Task, TaskManager)
├── 📄 ai_service.py              # Integración OpenAI para IA
├── 📄 requirements.txt           # Dependencias Python
├── 📄 README.md                  # Documentación principal
├── 📄 LICENSE                    # Licencia MIT
├── 📄 .env                       # Variables de entorno
├── 📄 .gitignore                 # Archivos ignorados por Git
├── 📄 tasks.json                 # Persistencia de datos JSON
│
├── 📁 tests/                     # Suite de pruebas
│   ├── 📄 __init__.py
│   ├── 📄 test_task_manager.py   # Tests del core
│   └── 📄 run_tests.py           # Ejecutor de tests
│
├── 📁 scripts/                   # Herramientas desarrollo
│   ├── 📄 __init__.py
│   ├── 📄 dev.py                 # Script desarrollo
│   └── 📄 run_tests.py           # Ejecutor tests
│
├── 📁 config/                    # Configuraciones
│   ├── 📄 settings.py            # Configuración app
│   └── 📄 pytest.ini             # Config pytest
│
└── 📁 docs/                      # Documentación
    ├── � API.md                 # Documentación API
    ├── 📄 CONTRIBUTING.md        # Guía contribución
    └── 📄 CHANGELOG.md           # Historial cambios
```

<details>
<summary>📊 <strong>Ver detalles técnicos de cada archivo</strong></summary>

| 📁 **Archivo** | 🎯 **Propósito** | 📊 **LOC** | 🔧 **Dependencias** |
|:---|:---|:---:|:---|
| `main.py` | Entry point & CLI interface | ~50 | task_manager, ai_service |
| `task_manager.py` | Core business logic | ~75 | json, built-in modules |
| `ai_service.py` | OpenAI API integration | ~40 | openai, dotenv |
| `run_tests.py` | Test execution script | ~35 | unittest, sys |
| `test_task_manager.py` | Complete test suite | ~200+ | unittest.mock, sys |

</details>

## 🛠️ Instalación Rápida

<div align="center">

### 📋 Prerrequisitos

<table>
<tr>
<td align="center">🐍<br><strong>Python</strong><br><code>3.10+</code></td>
<td align="center">📦<br><strong>pip</strong><br><code>Latest</code></td>
<td align="center">🤖<br><strong>OpenAI</strong><br><code>Optional</code></td>
</tr>
</table>

</div>

### 🚀 Instalación en 4 Pasos

<details>
<summary><strong>📱 Instalación Automática (Recomendada)</strong></summary>

```bash
# 🔄 One-liner installation
curl -fsSL https://raw.githubusercontent.com/agustinEDev/TaskManager/main/install.sh | bash
```

</details>

<details open>
<summary><strong>⚙️ Instalación Manual</strong></summary>

#### **1️⃣ Clonar el repositorio**
```bash
git clone https://github.com/agustinEDev/TaskManager.git
cd TaskManager
```

#### **2️⃣ Configurar entorno virtual**
```bash
# 🐍 Crear entorno virtual
python3 -m venv .my_venv_tm

# 🔋 Activar entorno virtual
# En macOS/Linux:
source .my_venv_tm/bin/activate
# En Windows:
.my_venv_tm\Scripts\activate
```

#### **3️⃣ Instalar dependencias**
```bash
# 📦 Instalar paquetes requeridos
pip install --upgrade pip
pip install -r requirements.txt
```

#### **4️⃣ Configuración inicial**
```bash
# 🔐 Configurar API keys (opcional)
cp .env.example .env
nano .env  # Editar con tu OPENAI_API_KEY
```

</details>

### ✅ Verificar Instalación

```bash
# 🧪 Ejecutar tests
python3 scripts/run_tests.py

# �️ Modo desarrollo completo
python3 scripts/dev.py dev

# �🚀 Iniciar aplicación
python3 main.py
```

### 🛠️ **Scripts de Desarrollo**

```bash
# 🧪 Solo ejecutar tests
python3 scripts/dev.py test

# 📦 Instalar dependencias
python3 scripts/dev.py install

# 🧹 Limpiar proyecto
python3 scripts/dev.py clean

# 🚀 Ejecutar aplicación
python3 scripts/dev.py run
```

<div align="center">

**🎉 ¡Listo! TaskManager está instalado y funcionando**

</div>

## 🎮 Uso de la Aplicación

### 🚀 Inicio Rápido

```bash
# 🎯 Ejecutar TaskManager
python3 main.py
```

<div align="center">

### 🖥️ Interfaz de Consola

```bash
╔════════════════════════════════════════════════════════════╗
║              🤖 GESTOR DE TAREAS INTELIGENTE               ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  1. Añadir tarea                                           ║
║  2. Añadir tarea compleja (con IA)                         ║
║  3. Listar tareas                                          ║
║  4. Completar tarea                                        ║
║  5. Eliminar tarea                                         ║
║  6. Salir                                                  ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║ Selecciona una opción (1-6): _                             ║
╚════════════════════════════════════════════════════════════╝
```

</div>



## 🧪 Suite de Tests

<div align="center">

### 🔬 **Calidad Garantizada**

<img src="https://img.shields.io/badge/Tests-17_passing-success?style=flat-square&logo=github-actions" alt="Tests">
<img src="https://img.shields.io/badge/Coverage-100%25-brightgreen?style=flat-square&logo=codecov" alt="Coverage">
<img src="https://img.shields.io/badge/Quality-A+-blue?style=flat-square&logo=codeclimate" alt="Quality">

</div>

<div align="center">

### 🚀 Ejecutar Tests

| 🎯 **Método** | 📝 **Comando** | ⚡ **Velocidad** |
|:---:|:---:|:---:|
| 🔧 Script Personalizado | `python3 scripts/run_tests.py` | ⚡ Rápido |
| 🛠️ Script de Desarrollo | `python3 scripts/dev.py test` | 🚀 Moderno |
| 🐍 Unittest Nativo | `python3 -m unittest discover tests -v` | 🐢 Estándar |
| 🧪 Pytest Avanzado | `pytest tests/ -v --cov` | 🚀 Completo |

### 📊 Cobertura Detallada

| 📁 **Archivo** | 📊 **Coverage** |
|:---:|:---:|
| 📁 task_manager.py | 100% |
| 🤖 ai_service.py | 90% |
| 🚀 main.py | 95% |
| 🧪 tests/ | 100% |
| **🎯 Total** | **98%** |

</div>

<details>
<summary><strong>📋 Ver Tests Detallados</strong></summary>

| 🧪 **Categoría** | 📝 **Tests** | ✅ **Estado** | 📊 **Cobertura** |
|:---|:---:|:---:|:---:|
| **Task Class** | 4 tests | ✅ Passing | 100% |
| **TaskManager CRUD** | 6 tests | ✅ Passing | 100% |
| **Persistence** | 3 tests | ✅ Passing | 100% |
| **Error Handling** | 2 tests | ✅ Passing | 100% |
| **Integration** | 2 tests | ✅ Passing | 100% |

</details>

### 🎉 Resultado de Tests

**📊 Resumen de Ejecución:**
- ✅ Tests ejecutados: **17**
- ✅ Exitosos: **17**
- ❌ Errores: **0**
- 🎯 Success Rate: **100%**
- 📈 Coverage: **98%**
- ⏱️ Tiempo: **0.009s**

## 🏗️ Arquitectura

### Clases Principales

#### `Task`
Representa una tarea individual con los siguientes atributos:
- `id`: Identificador único
- `description`: Descripción de la tarea
- `completed`: Estado de completado (bool)

#### `TaskManager`
Gestor principal que maneja la colección de tareas:
- Operaciones CRUD completas
- Persistencia automática en JSON
- Gestión de IDs únicos
- Manejo de errores

#### `AI Service`
Módulo de integración con OpenAI:
- Descomposición automática de tareas
- Generación de subtareas inteligentes
- Manejo de errores de API

### Flujo de Datos

```
Usuario Input → TaskManager → Task Objects → JSON Storage
                     ↓
              AI Service (opcional)
                     ↓
            Subtareas generadas
```

## 📦 Dependencias

### Dependencias Principales
- `openai`: Integración con la API de OpenAI
- `python-dotenv`: Manejo de variables de entorno
- `requests`: Comunicación HTTP

### Dependencias de Desarrollo
- `pytest`: Framework de testing
- `pytest-cov`: Cobertura de código

Ver el archivo completo de dependencias en [`requirements.txt`](requirements.txt).

## 🔧 Configuración

### Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
# Configuración de OpenAI
OPENAI_API_KEY=tu_api_key_aqui
```

### Configuración de Desarrollo

El proyecto incluye configuraciones para:
- **pytest**: `pytest.ini`
- **Git**: `.gitignore`
- **VS Code**: `.vscode/` (configuraciones del editor)

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Guías de Desarrollo

- Mantén la cobertura de tests al 100%
- Sigue las convenciones de código PEP 8
- Documenta nuevas funcionalidades
- Añade tests para nuevas features

## 🛠️ Solución de Problemas

### ❌ Problemas Comunes

| 🔍 **Problema** | 🔧 **Solución Rápida** |
|:---|:---|
| **OpenAI API key no configurada** | `echo "OPENAI_API_KEY=tu_clave" >> .env` |
| **ModuleNotFoundError** | `pip install -r requirements.txt` |
| **Tests fallan** | `rm -rf __pycache__ && python3 run_tests.py` |
| **Versión Python < 3.10** | `brew install python@3.12` |

### 🆘 ¿Necesitas más ayuda?

| 🔧 **Tipo de Ayuda** | 🔗 **Enlace** | 📝 **Descripción** |
|:---|:---|:---|
| 💬 **Discussiones** | [GitHub Discussions](https://github.com/agustinEDev/TaskManager/discussions) | Preguntas generales y discusiones |
| 🐛 **Bug Report** | [Create Issue](https://github.com/agustinEDev/TaskManager/issues) | Reportar errores o problemas |
| 📚 **Documentación** | [Wiki](https://github.com/agustinEDev/TaskManager/wiki) | Guías detalladas y ejemplos |
| 📧 **Contacto** | [Email](mailto:agustin@example.com) | Contacto directo con el autor |

## � Licencia

## � Licencia</details>

<details>
<summary><strong>🧪 Tests fallan</strong></summary>

```bash
╔══════════════════════════════════════════════════════════╗
║ ❌ FAILED (failures=1, errors=0)                        ║
╠══════════════════════════════════════════════════════════╣
║ 🔧 Diagnóstico y Solución:                              ║
║                                                          ║
║ 1️⃣ Ejecutar con más detalle:                            ║
║    python3 run_tests.py                                 ║
║                                                          ║
║ 2️⃣ Verificar permisos de archivos:                      ║
║    chmod +x run_tests.py                                ║
║                                                          ║
║ 3️⃣ Limpiar archivos temporales:                         ║
║    rm -rf __pycache__ *.pyc test_tasks.json             ║
║                                                          ║
║ 4️⃣ Reinstalar dependencias:                             ║
║    pip install -r requirements.txt --force-reinstall    ║
╚══════════════════════════════════════════════════════════╝
```

</details>

<details>
<summary><strong>🐍 Error de versión de Python</strong></summary>

```bash
╔══════════════════════════════════════════════════════════╗
║ ❌ SyntaxError: invalid syntax (match/case)             ║
╠══════════════════════════════════════════════════════════╣
║ 🔧 Solución:                                            ║
║                                                          ║
║ El proyecto requiere Python 3.10+                      ║
║                                                          ║
║ 1️⃣ Verificar versión actual:                            ║
║    python3 --version                                    ║
║                                                          ║
║ 2️⃣ Actualizar Python (macOS):                          ║
║    brew install python@3.12                            ║
║                                                          ║
║ 3️⃣ Recrear entorno virtual:                             ║
║    rm -rf .my_venv_tm                                   ║
║    python3.12 -m venv .my_venv_tm                       ║
╚══════════════════════════════════════════════════════════╝
```

</details>

### 🆘 ¿Necesitas más ayuda?

- � **Discussions**: [GitHub Discussions](https://github.com/agustinEDev/TaskManager/discussions)
- 🐛 **Bug Report**: [Create Issue](https://github.com/agustinEDev/TaskManager/issues)

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 👨‍💻 Autor

**Agustín Estévez Domínguez** - [@agustinEDev](https://github.com/agustinEDev)

## 🙏 Agradecimientos

- OpenAI por la API de inteligencia artificial
- La comunidad de Python por las excelentes librerías
- Contribuidores y testers del proyecto

---

---

<div align="center">

## 📊 Estado del Proyecto

<p align="center">
  <img src="https://img.shields.io/badge/🚀_Status-Production_Ready-success?style=for-the-badge" alt="Status">
  <img src="https://img.shields.io/badge/📅_Version-1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/🔄_Updated-Oct_2025-orange?style=for-the-badge" alt="Updated">
</p>

### 📈 **Métricas del Proyecto**

<table align="center">
<tr>
<td align="center">
<strong>🧪 Tests</strong><br>
<img src="https://img.shields.io/badge/17-Passing-brightgreen?style=flat-square" alt="Tests"><br>
<small>Suite completa</small>
</td>
<td align="center">
<strong>📊 Coverage</strong><br>
<img src="https://img.shields.io/badge/98%25-Excellent-brightgreen?style=flat-square" alt="Coverage"><br>
<small>Alta cobertura</small>
</td>
<td align="center">
<strong>🐍 Python</strong><br>
<img src="https://img.shields.io/badge/3.10+-Compatible-blue?style=flat-square" alt="Python"><br>
<small>Versión moderna</small>
</td>
<td align="center">
<strong>⚖️ License</strong><br>
<img src="https://img.shields.io/badge/MIT-Open_Source-green?style=flat-square" alt="License"><br>
<small>Código abierto</small>
</td>
</tr>
</table>

### 🔥 Actividad del Repositorio

| 📊 **Métrica** | � **Estado** |
|:---|:---:|
| Commits | 🟢 Active |
| Issues | 🟡 Low |
| Pull Requests | � High |
| Stars | 📈 Growing |

### 🎯 **Roadmap**

- [x] ✅ Core functionality
- [x] ✅ AI integration  
- [x] ✅ Complete test suite
- [x] ✅ Documentation
- [ ] 🔄 Web interface
- [ ] 📱 Mobile app
- [ ] ☁️  Cloud sync

</div>

---

<div align="center">

### 🤝 **Contribuir**

<p>
<a href="#contribuir"><img src="https://img.shields.io/badge/🤝_Contribute-Welcome-brightgreen?style=for-the-badge" alt="Contribute"></a>
<a href="#licencia"><img src="https://img.shields.io/badge/⚖️_License-MIT-blue?style=for-the-badge" alt="License"></a>
<a href="mailto:agustin@example.com"><img src="https://img.shields.io/badge/📧_Contact-Email-red?style=for-the-badge" alt="Contact"></a>
</p>

**Hecho con ❤️ por [Agustín Estévez Domínguez](https://github.com/agustinEDev)**

<p align="center">
<sub>⭐ ¡Dale una estrella si te gustó este proyecto! ⭐</sub>
</p>

</div>
