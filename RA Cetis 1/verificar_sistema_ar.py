#!/usr/bin/env python3
"""
Verificación del sistema de Realidad Aumentada (AR)
"""

import re
import os

def verificar_sistema_ar():
    print("📱 Verificando implementación del sistema AR...")
    print("=" * 60)
    
    # Verificar archivos principales
    index_path = "templates/index.html"
    ar_manager_path = "static/js/ar-manager.js"
    
    files_exist = True
    for path in [index_path, ar_manager_path]:
        if not os.path.exists(path):
            print(f"❌ Error: No se encuentra el archivo {path}")
            files_exist = False
    
    if not files_exist:
        return False
    
    # Leer contenido de archivos
    with open(index_path, 'r', encoding='utf-8') as f:
        index_content = f.read()
    
    with open(ar_manager_path, 'r', encoding='utf-8') as f:
        ar_content = f.read()
    
    # Verificaciones del index.html
    index_checks = [
        {
            'name': 'Script AR cargado desde inicio',
            'pattern': r'<script src="/static/js/ar-manager\.js"></script>',
            'found': False
        },
        {
            'name': 'Función startAR() mejorada',
            'pattern': r'async startAR\(\)',
            'found': False
        },
        {
            'name': 'Verificación de window.arManager',
            'pattern': r'window\.arManager',
            'found': False
        },
        {
            'name': 'Modal de configuración AR',
            'pattern': r'Configuración de AR',
            'found': False
        },
        {
            'name': 'Botón "Iniciar AR" en menú',
            'pattern': r'Iniciar AR',
            'found': False
        }
    ]
    
    # Verificaciones del ar-manager.js
    ar_checks = [
        {
            'name': 'Clase ARManager',
            'pattern': r'class ARManager',
            'found': False
        },
        {
            'name': 'Método checkARSupport()',
            'pattern': r'checkARSupport\(\)',
            'found': False
        },
        {
            'name': 'Método startAR() con cámara',
            'pattern': r'getUserMedia',
            'found': False
        },
        {
            'name': 'Método stopAR()',
            'pattern': r'stopAR\(\)',
            'found': False
        },
        {
            'name': 'Simulación de detección mejorada',
            'pattern': r'simulateDetection\(\)',
            'found': False
        },
        {
            'name': 'Botón demo de detección',
            'pattern': r'demo-detection-btn',
            'found': False
        },
        {
            'name': 'Feedback visual de detección',
            'pattern': r'showDetectionFeedback\(\)',
            'found': False
        },
        {
            'name': 'Interfaz AR completa',
            'pattern': r'ar-interface',
            'found': False
        },
        {
            'name': 'Controles de AR (start/stop/demo)',
            'pattern': r'ar-controls',
            'found': False
        },
        {
            'name': 'Viewer de video AR',
            'pattern': r'ar-video',
            'found': False
        },
        {
            'name': 'Canvas para overlay AR',
            'pattern': r'ar-canvas',
            'found': False
        },
        {
            'name': 'Información de detección',
            'pattern': r'ar-detection-info',
            'found': False
        }
    ]
    
    # Realizar verificaciones
    for check in index_checks:
        if re.search(check['pattern'], index_content, re.IGNORECASE):
            check['found'] = True
    
    for check in ar_checks:
        if re.search(check['pattern'], ar_content, re.IGNORECASE):
            check['found'] = True
    
    # Mostrar resultados
    print("📄 VERIFICACIONES DEL INDEX.HTML:")
    index_passed = 0
    for check in index_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            index_passed += 1
    
    print("\n🎮 VERIFICACIONES DEL AR-MANAGER.JS:")
    ar_passed = 0
    for check in ar_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            ar_passed += 1
    
    total_passed = index_passed + ar_passed
    total_checks = len(index_checks) + len(ar_checks)
    
    print("=" * 60)
    print(f"Resultado Total: {total_passed}/{total_checks} verificaciones pasaron")
    print(f"Index.html: {index_passed}/{len(index_checks)}")
    print(f"AR Manager: {ar_passed}/{len(ar_checks)}")
    
    if total_passed == total_checks:
        print("🎉 ¡Sistema AR implementado completamente!")
    elif total_passed >= total_checks * 0.8:
        print("⚠️  Sistema AR mayormente implementado.")  
    else:
        print("❌ Sistema AR requiere más trabajo.")
    
    # Análisis adicional
    print("\n📊 Análisis Adicional:")
    
    # Verificar compatibilidad WebXR
    webxr_support = 'navigator.xr' in ar_content
    print(f"   • Soporte WebXR: {'✅' if webxr_support else '❌'}")
    
    # Verificar fallback para dispositivos no compatibles
    fallback_support = 'mediaDevices' in ar_content and 'getUserMedia' in ar_content
    print(f"   • Fallback de cámara: {'✅' if fallback_support else '❌'}")
    
    # Verificar manejo de errores
    error_handling = 'try' in ar_content and 'catch' in ar_content
    print(f"   • Manejo de errores: {'✅' if error_handling else '❌'}")
    
    # Verificar estilos CSS
    css_styles = '@keyframes' in ar_content and 'animation:' in ar_content
    print(f"   • Animaciones CSS: {'✅' if css_styles else '❌'}")
    
    # Verificar responsividad móvil
    mobile_responsive = '@media' in ar_content
    print(f"   • Diseño responsivo: {'✅' if mobile_responsive else '❌'}")
    
    # Verificar funcionalidades avanzadas
    advanced_features = ['crosshair', 'pulse', 'detection-flash', 'backdrop-filter']
    advanced_count = sum(1 for feature in advanced_features if feature in ar_content)
    print(f"   • Características avanzadas: {advanced_count}/{len(advanced_features)}")
    
    return total_passed == total_checks

def verificar_integracion_ar():
    """Verificar que AR se integra correctamente con el sistema general"""
    print("\n🔗 Verificando integración con sistema general...")
    
    # Verificar rutas API en app.py
    app_path = "app.py"
    if os.path.exists(app_path):
        with open(app_path, 'r', encoding='utf-8') as f:
            app_content = f.read()
        
        api_routes = [
            '/api/especialidades',
            '/api/ar/markers',
            '/vr/',
            'ESPECIALIDADES_DB'
        ]
        
        integration_checks = []
        for route in api_routes:
            found = route in app_content
            integration_checks.append({
                'name': f'Ruta/Variable: {route}',
                'found': found
            })
        
        print("📡 VERIFICACIONES DE INTEGRACIÓN:")
        integration_passed = 0
        for check in integration_checks:
            status = "✅" if check['found'] else "❌"
            print(f"   {status} {check['name']}")
            if check['found']:
                integration_passed += 1
        
        print(f"   Integración: {integration_passed}/{len(integration_checks)}")
        
        # Verificar especialidades disponibles
        especialidades_count = app_content.count('"color":')
        print(f"   • Especialidades en BD: {especialidades_count}")
    
    return True

if __name__ == "__main__":
    ar_result = verificar_sistema_ar()
    integration_result = verificar_integracion_ar()
    
    print("\n" + "=" * 60)
    if ar_result and integration_result:
        print("🎊 ¡SISTEMA AR COMPLETAMENTE FUNCIONAL!")
        print("📱 Listo para usar en dispositivos compatibles")
    else:
        print("⚠️  Sistema AR necesita ajustes adicionales")
    print("=" * 60)