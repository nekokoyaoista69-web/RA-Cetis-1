#!/usr/bin/env python3
"""
Script de pruebas para RA-CETIS1
Verifica que todos los componentes funcionen correctamente
"""

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("⚠️  Módulo 'requests' no disponible. Instalalo con: pip install requests")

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
    print("⚠️  Módulo de configuración no disponible")

class TestRAApp:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url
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

    def test_configuracion(self):
        """Prueba la configuración del sistema"""
        print("\n🔧 Probando configuración del sistema...")
        
        if not CONFIG_DISPONIBLE:
            self.log_resultado("Configuración disponible", False, "Módulo de configuración no encontrado")
            return
        
        # Validar configuración
        resultado = validar_configuracion()
        if resultado is True:
            self.log_resultado("Validación de configuración", True, f"{len(ESPECIALIDADES_CONFIG)} especialidades configuradas")
        else:
            self.log_resultado("Validación de configuración", False, f"{len(resultado)} errores encontrados")

    def test_servidor_activo(self):
        """Verifica si el servidor Flask está ejecutándose"""
        print("\n🌐 Probando servidor Flask...")
        
        if not REQUESTS_AVAILABLE:
            self.log_resultado("Servidor Flask activo", False, "Módulo requests no disponible")
            return
        
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            if response.status_code == 200:
                self.log_resultado("Servidor Flask activo", True, f"Status: {response.status_code}")
            else:
                self.log_resultado("Servidor Flask activo", False, f"Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            self.log_resultado("Servidor Flask activo", False, f"Error de conexión: {e}")

    def test_api_endpoints(self):
        """Prueba los endpoints de la API"""
        print("\n🔌 Probando endpoints de API...")
        
        if not REQUESTS_AVAILABLE:
            self.log_resultado("Endpoints de API", False, "Módulo requests no disponible")
            return
        
        endpoints = [
            ("/api/plantel", "Información del plantel"),
            ("/api/especialidades", "Lista de especialidades"),
            ("/api/mapa/campus", "Mapa del campus"),
            ("/api/buscar?q=electricidad", "Función de búsqueda")
        ]
        
        for endpoint, descripcion in endpoints:
            try:
                response = requests.get(f"{self.base_url}{endpoint}", timeout=5)
                if response.status_code == 200:
                    try:
                        data = response.json()
                        self.log_resultado(descripcion, True, f"Datos recibidos correctamente")
                    except json.JSONDecodeError:
                        self.log_resultado(descripcion, False, "Respuesta no es JSON válido")
                else:
                    self.log_resultado(descripcion, False, f"Status: {response.status_code}")
            except requests.exceptions.RequestException as e:
                self.log_resultado(descripcion, False, f"Error: {e}")

    def test_especialidades_especificas(self):
        """Prueba endpoints específicos de especialidades"""
        print("\n🎓 Probando especialidades específicas...")
        
        if not REQUESTS_AVAILABLE:
            self.log_resultado("Especialidades específicas", False, "Módulo requests no disponible")
            return
        
        especialidades_test = ['electricidad', 'programacion', 'mecatronica']
        
        for esp_id in especialidades_test:
            try:
                response = requests.get(f"{self.base_url}/api/especialidades/{esp_id}", timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    if 'nombre' in data and 'areas' in data:
                        areas_count = len(data['areas'])
                        self.log_resultado(f"Especialidad {esp_id}", True, f"{areas_count} áreas disponibles")
                    else:
                        self.log_resultado(f"Especialidad {esp_id}", False, "Estructura de datos incompleta")
                else:
                    self.log_resultado(f"Especialidad {esp_id}", False, f"Status: {response.status_code}")
            except requests.exceptions.RequestException as e:
                self.log_resultado(f"Especialidad {esp_id}", False, f"Error: {e}")

    def test_rutas_vr(self):
        """Prueba las rutas de VR"""
        print("\n🥽 Probando rutas de VR...")
        
        if not REQUESTS_AVAILABLE:
            self.log_resultado("Tour VR completo", False, "Módulo requests no disponible")
            return
        
        try:
            response = requests.get(f"{self.base_url}/vr/tour-completo", timeout=5)
            if response.status_code == 200:
                self.log_resultado("Tour VR completo", True, "Página cargada correctamente")
            else:
                self.log_resultado("Tour VR completo", False, f"Status: {response.status_code}")
        except requests.exceptions.RequestException as e:
            self.log_resultado("Tour VR completo", False, f"Error: {e}")

    def test_archivos_estaticos(self):
        """Verifica que los archivos estáticos estén disponibles"""
        print("\n📁 Probando archivos estáticos...")
        
        if not REQUESTS_AVAILABLE:
            self.log_resultado("Archivos estáticos", False, "Módulo requests no disponible")
            return
        
        archivos_test = [
            ("/static/js/ar-manager.js", "Script de AR"),
            ("/static/js/vr-manager.js", "Script de VR"),
            ("/static/css/advanced-styles.css", "Estilos avanzados")
        ]
        
        for archivo, descripcion in archivos_test:
            try:
                response = requests.get(f"{self.base_url}{archivo}", timeout=5)
                if response.status_code == 200:
                    self.log_resultado(descripcion, True, f"Archivo disponible ({len(response.content)} bytes)")
                else:
                    self.log_resultado(descripcion, False, f"Status: {response.status_code}")
            except requests.exceptions.RequestException as e:
                self.log_resultado(descripcion, False, f"Error: {e}")

    def test_estructura_directorios(self):
        """Verifica que la estructura de directorios sea correcta"""
        print("\n📂 Verificando estructura de directorios...")
        
        directorios_requeridos = [
            "static",
            "static/js",
            "static/css", 
            "static/images",
            "static/models",
            "templates",
            "config"
        ]
        
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        for directorio in directorios_requeridos:
            path_completo = os.path.join(base_path, directorio)
            if os.path.exists(path_completo):
                archivos_count = len([f for f in os.listdir(path_completo) if os.path.isfile(os.path.join(path_completo, f))])
                self.log_resultado(f"Directorio {directorio}", True, f"{archivos_count} archivos")
            else:
                self.log_resultado(f"Directorio {directorio}", False, "No existe")

    def ejecutar_todas_las_pruebas(self):
        """Ejecuta todas las pruebas disponibles"""
        print("🚀 Iniciando pruebas del sistema RA-CETIS1")
        print(f"⏰ Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🌐 URL base: {self.base_url}")
        print("=" * 60)
        
        # Ejecutar pruebas
        self.test_configuracion()
        self.test_estructura_directorios()
        self.test_servidor_activo()
        self.test_api_endpoints()
        self.test_especialidades_especificas()
        self.test_rutas_vr()
        self.test_archivos_estaticos()
        
        # Resumen final
        print("\n" + "=" * 60)
        print("📋 RESUMEN DE PRUEBAS")
        print("=" * 60)
        
        total_pruebas = len(self.resultados)
        pruebas_exitosas = len([r for r in self.resultados if "✅ PASS" in r])
        pruebas_fallidas = len([r for r in self.resultados if "❌ FAIL" in r])
        
        print(f"Total de pruebas: {total_pruebas}")
        print(f"Exitosas: {pruebas_exitosas}")
        print(f"Fallidas: {pruebas_fallidas}")
        print(f"Porcentaje de éxito: {(pruebas_exitosas/total_pruebas)*100:.1f}%")
        
        if self.errores:
            print("\n❌ ERRORES ENCONTRADOS:")
            for error in self.errores:
                print(f"  • {error}")
        else:
            print("\n🎉 ¡Todas las pruebas pasaron exitosamente!")
        
        return len(self.errores) == 0

    def generar_reporte(self, archivo_salida="test_report.txt"):
        """Genera un reporte detallado de las pruebas"""
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            f.write("REPORTE DE PRUEBAS - RA-CETIS1\n")
            f.write("=" * 50 + "\n")
            f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"URL base: {self.base_url}\n\n")
            
            for resultado in self.resultados:
                f.write(f"{resultado}\n")
            
            f.write(f"\nResumen: {len([r for r in self.resultados if '✅' in r])}/{len(self.resultados)} pruebas exitosas\n")
        
        print(f"📄 Reporte guardado en: {archivo_salida}")

def main():
    """Función principal del script de pruebas"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Pruebas para RA-CETIS1')
    parser.add_argument('--url', default='http://localhost:8080', 
                       help='URL base del servidor (default: http://localhost:8080)')
    parser.add_argument('--reporte', action='store_true',
                       help='Generar reporte de pruebas')
    
    args = parser.parse_args()
    
    # Crear instancia de pruebas
    tester = TestRAApp(args.url)
    
    # Ejecutar pruebas
    exito_total = tester.ejecutar_todas_las_pruebas()
    
    # Generar reporte si se solicita
    if args.reporte:
        tester.generar_reporte()
    
    # Salir con código apropiado
    sys.exit(0 if exito_total else 1)

if __name__ == "__main__":
    main()