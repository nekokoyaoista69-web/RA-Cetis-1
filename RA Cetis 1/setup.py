#!/usr/bin/env python3
"""
Script de instalación y configuración para RA-CETIS1
Instala dependencias y configura el entorno
"""

import subprocess
import sys
import os

def instalar_dependencias():
    """Instala las dependencias necesarias"""
    print("🔧 Instalando dependencias...")
    
    try:
        # Actualizar pip
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Instalar dependencias desde requirements.txt
        requirements_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
        if os.path.exists(requirements_path):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_path])
            print("✅ Dependencias instaladas correctamente")
        else:
            print("⚠️  Archivo requirements.txt no encontrado")
            # Instalar dependencias básicas
            subprocess.check_call([sys.executable, "-m", "pip", "install", "Flask", "requests"])
            print("✅ Dependencias básicas instaladas")
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Error instalando dependencias: {e}")
        return False
    
    return True

def verificar_estructura():
    """Verifica que la estructura de directorios sea correcta"""
    print("📁 Verificando estructura de directorios...")
    
    directorios_requeridos = [
        "static",
        "static/js", 
        "static/css",
        "static/images",
        "static/models",
        "templates",
        "config"
    ]
    
    base_path = os.path.dirname(__file__)
    
    for directorio in directorios_requeridos:
        path_completo = os.path.join(base_path, directorio)
        if not os.path.exists(path_completo):
            os.makedirs(path_completo, exist_ok=True)
            print(f"✅ Creado directorio: {directorio}")
        else:
            print(f"✅ Directorio existe: {directorio}")

def crear_archivos_faltantes():
    """Crea archivos necesarios si no existen"""
    print("📄 Verificando archivos necesarios...")
    
    archivos_necesarios = {
        "static/images/.gitkeep": "# Placeholder para imágenes\n",
        "static/models/.gitkeep": "# Placeholder para modelos 3D\n",
        "static/sounds/.gitkeep": "# Placeholder para archivos de audio\n"
    }
    
    base_path = os.path.dirname(__file__)
    
    for archivo, contenido in archivos_necesarios.items():
        path_completo = os.path.join(base_path, archivo)
        directorio = os.path.dirname(path_completo)
        
        # Crear directorio si no existe
        os.makedirs(directorio, exist_ok=True)
        
        if not os.path.exists(path_completo):
            with open(path_completo, 'w', encoding='utf-8') as f:
                f.write(contenido)
            print(f"✅ Creado archivo: {archivo}")

def mostrar_instrucciones():
    """Muestra instrucciones de uso"""
    print("\n" + "="*60)
    print("🎉 INSTALACIÓN COMPLETA")
    print("="*60)
    print("Para ejecutar la aplicación:")
    print("  python app.py")
    print("\nPara ejecutar las pruebas:")
    print("  python tests/test_system.py")
    print("\nPara abrir en el navegador:")
    print("  http://localhost:5000")
    print("\nCaracterísticas disponibles:")
    print("  🔌 Realidad Aumentada")
    print("  🥽 Tour Virtual")
    print("  🎓 9 Especialidades técnicas")
    print("  🗺️  Mapa interactivo del campus")
    print("="*60)

def main():
    print("🚀 Configurando RA-CETIS1...")
    print("="*60)
    
    # Verificar Python
    if sys.version_info < (3, 7):
        print("❌ Se requiere Python 3.7 o superior")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detectado")
    
    # Instalar dependencias
    if not instalar_dependencias():
        sys.exit(1)
    
    # Verificar estructura
    verificar_estructura()
    
    # Crear archivos faltantes
    crear_archivos_faltantes() 
    
    # Mostrar instrucciones
    mostrar_instrucciones()

if __name__ == "__main__":
    main()