#!/usr/bin/env python3
"""
Script de desarrollo para TaskManager
Facilita tareas comunes de desarrollo
"""
import os
import sys
import subprocess
import argparse

def run_tests():
    """Ejecutar todos los tests"""
    print("🧪 Ejecutando tests...")
    result = subprocess.run([sys.executable, "scripts/run_tests.py"], 
                          capture_output=False)
    return result.returncode == 0

def run_app():
    """Ejecutar la aplicación principal"""
    print("🚀 Iniciando TaskManager...")
    subprocess.run([sys.executable, "main.py"])

def install_deps():
    """Instalar dependencias"""
    print("📦 Instalando dependencias...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def clean_project():
    """Limpiar archivos temporales"""
    print("🧹 Limpiando proyecto...")
    
    # Limpiar __pycache__
    for root, dirs, files in os.walk("."):
        if "__pycache__" in dirs:
            import shutil
            shutil.rmtree(os.path.join(root, "__pycache__"))
            print(f"   Eliminado: {os.path.join(root, '__pycache__')}")
    
    # Limpiar archivos .pyc
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".pyc"):
                os.remove(os.path.join(root, file))
                print(f"   Eliminado: {os.path.join(root, file)}")
    
    print("✅ Proyecto limpiado")

def main():
    parser = argparse.ArgumentParser(description="TaskManager Development Script")
    parser.add_argument("command", choices=["test", "run", "install", "clean", "dev"], 
                       help="Comando a ejecutar")
    
    args = parser.parse_args()
    
    if args.command == "test":
        success = run_tests()
        sys.exit(0 if success else 1)
    elif args.command == "run":
        run_app()
    elif args.command == "install":
        install_deps()
    elif args.command == "clean":
        clean_project()
    elif args.command == "dev":
        print("🛠️  Modo desarrollo:")
        print("1. Limpiando proyecto...")
        clean_project()
        print("2. Instalando dependencias...")
        install_deps()
        print("3. Ejecutando tests...")
        if run_tests():
            print("4. ✅ Todo listo para desarrollo!")
        else:
            print("4. ❌ Los tests fallaron")
            sys.exit(1)

if __name__ == "__main__":
    main()