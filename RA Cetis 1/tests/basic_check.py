#!/usr/bin/env python3
"""
Script de verificación básica para RA-CETIS1
Verifica la configuración y estructura sin dependencias externas
"""

import json
import sys
import os
from datetime import datetime

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from config.advanced_config import validar_configuracion, ESPECIALIDADES_CONFIG, PLANTEL_CONFIG
    CONFIG_DISPONIBLE = True
except ImportError:
    CONFIG_DISPONIBLE = False

class BasicSystemCheck:
    def __init__(self):
        self.resultados = []
        self.errores = []

    def log_resultado(self, test_name, success, message=""):
        """Registra el resultado de una prueba"""
        status = "✅ PASS" if success else "❌ FAIL"
        resultado = f"{status} {test_name}"
        if message:
            resultado += f" - {message}"
        
        self.resultados.append(resultado)
        print(resultado)
        
        if not success:
            self.errores.append(f"{test_name}: {message}")

    def test_python_version(self):
        """Verifica la versión de Python"""
        print("\n🐍 Verificando Python...")
        
        version = sys.version_info
        if version >= (3, 7):
            self.log_resultado("Versión Python", True, f"Python {version.major}.{version.minor}.{version.micro}")
        else:
            self.log_resultado("Versión Python", False, f"Se requiere Python 3.7+, encontrado {version.major}.{version.minor}")

    def test_configuracion(self):
        """Prueba la configuración del sistema"""
        print("\n🔧 Verificando configuración...")
        
        if not CONFIG_DISPONIBLE:
            self.log_resultado("Configuración disponible", False, "Módulo de configuración no encontrado")
            return
        
        resultado = validar_configuracion()
        if resultado is True:
            self.log_resultado("Validación de configuración", True, f"{len(ESPECIALIDADES_CONFIG)} especialidades configuradas")
        else:
            self.log_resultado("Validación de configuración", False, f"{len(resultado)} errores encontrados")

    def test_estructura_directorios(self):
        """Verifica la estructura de directorios"""
        print("\n📂 Verificando estructura...")
        
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        directorios_requeridos = [
            ("app.py", "Aplicación principal"),
            ("templates", "Plantillas HTML"),
            ("static", "Archivos estáticos"),
            ("static/js", "Scripts JavaScript"),
            ("static/css", "Hojas de estilo"),
            ("config", "Archivos de configuración")
        ]
        
        for item, descripcion in directorios_requeridos:
            path_completo = os.path.join(base_path, item)
            if os.path.exists(path_completo):
                if os.path.isfile(path_completo):
                    size = os.path.getsize(path_completo)
                    self.log_resultado(descripcion, True, f"Archivo ({size} bytes)")
                else:
                    files_count = len([f for f in os.listdir(path_completo) if os.path.isfile(os.path.join(path_completo, f))])
                    self.log_resultado(descripcion, True, f"Directorio ({files_count} archivos)")
            else:
                self.log_resultado(descripcion, False, "No existe")

    def test_archivos_criticos(self):
        """Verifica archivos críticos del sistema"""
        print("\n📄 Verificando archivos críticos...")
        
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        archivos_criticos = [
            ("templates/index.html", "Página principal"),
            ("templates/vr_tour.html", "Tour virtual"),
            ("static/js/ar-manager.js", "Gestor AR"),
            ("static/js/vr-manager.js", "Gestor VR"),
            ("static/css/advanced-styles.css", "Estilos avanzados"),
            ("config/advanced_config.py", "Configuración avanzada")
        ]
        
        for archivo, descripcion in archivos_criticos:
            path_completo = os.path.join(base_path, archivo)
            if os.path.exists(path_completo):
                size = os.path.getsize(path_completo)
                self.log_resultado(descripcion, True, f"{size} bytes")
            else:
                self.log_resultado(descripcion, False, "Archivo faltante")

    def test_imports_basicos(self):
        """Verifica que los imports básicos funcionen"""
        print("\n📦 Verificando imports...")
        
        # Test Flask
        try:
            import flask
            self.log_resultado("Flask disponible", True, f"Versión {flask.__version__}")
        except ImportError:
            self.log_resultado("Flask disponible", False, "pip install flask")
        
        # Test json (built-in)
        try:
            import json
            test_data = {"test": True}
            json.dumps(test_data)
            self.log_resultado("JSON funcional", True, "Módulo built-in")
        except Exception as e:
            self.log_resultado("JSON funcional", False, str(e))

    def test_configuracion_especialidades(self):
        """Verifica que las especialidades estén bien configuradas"""
        print("\n🎓 Verificando especialidades...")
        
        if not CONFIG_DISPONIBLE:
            self.log_resultado("Especialidades configuradas", False, "Configuración no disponible")
            return
        
        especialidades_esperadas = [
            'electricidad', 'programacion', 'mecatronica', 'automotriz',
            'electromovilidad', 'inteligencia_artificial', 'soporte_computo',
            'robotica', 'comercio_internacional'
        ]
        
        for esp_id in especialidades_esperadas:
            if esp_id in ESPECIALIDADES_CONFIG:
                esp = ESPECIALIDADES_CONFIG[esp_id]
                areas_count = len(esp.get('areas', {}))
                self.log_resultado(f"Especialidad {esp_id}", True, f"{areas_count} áreas")
            else:
                self.log_resultado(f"Especialidad {esp_id}", False, "No configurada")

    def generar_reporte_basico(self):
        """Genera un reporte básico del sistema"""
        print("\n" + "="*60)
        print("📋 REPORTE DE VERIFICACIÓN BÁSICA")
        print("="*60)
        
        total_pruebas = len(self.resultados)
        pruebas_exitosas = len([r for r in self.resultados if "✅ PASS" in r])
        pruebas_fallidas = len([r for r in self.resultados if "❌ FAIL" in r])
        
        print(f"🔍 Total de verificaciones: {total_pruebas}")
        print(f"✅ Exitosas: {pruebas_exitosas}")
        print(f"❌ Fallidas: {pruebas_fallidas}")
        print(f"📊 Porcentaje de éxito: {(pruebas_exitosas/total_pruebas)*100:.1f}%")
        
        if self.errores:
            print(f"\n⚠️  PROBLEMAS ENCONTRADOS ({len(self.errores)}):")
            for i, error in enumerate(self.errores, 1):
                print(f"  {i}. {error}")
        else:
            print("\n🎉 ¡Sistema verificado exitosamente!")
        
        # Recomendaciones
        print(f"\n💡 RECOMENDACIONES:")
        print("• Ejecutar: python setup.py (para instalación completa)")
        print("• Para pruebas avanzadas: pip install requests && python tests/test_system.py")
        print("• Iniciar aplicación: python app.py")
        
        return len(self.errores) == 0

    def ejecutar_verificacion_completa(self):
        """Ejecuta todas las verificaciones disponibles"""
        print("🔍 VERIFICACIÓN BÁSICA DEL SISTEMA RA-CETIS1")
        print(f"⏰ Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        
        self.test_python_version()
        self.test_estructura_directorios()
        self.test_archivos_criticos()
        self.test_imports_basicos()
        self.test_configuracion()
        self.test_configuracion_especialidades()
        
        return self.generar_reporte_basico()

def main():
    """Función principal"""
    checker = BasicSystemCheck()
    exito = checker.ejecutar_verificacion_completa()
    sys.exit(0 if exito else 1)

if __name__ == "__main__":
    main()