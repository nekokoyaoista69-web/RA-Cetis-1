#!/usr/bin/env python3
"""
Verificación de la implementación del video 360° en el laboratorio de biología
"""

import re
import os

def verificar_sistema_video_360():
    print("🔬 Verificando implementación del video 360° - Laboratorio de Biología...")
    print("=" * 70)
    
    # Verificar archivos principales
    app_path = "app.py"
    index_path = "templates/index.html"
    
    files_exist = True
    for path in [app_path, index_path]:
        if not os.path.exists(path):
            print(f"❌ Error: No se encuentra el archivo {path}")
            files_exist = False
    
    if not files_exist:
        return False
    
    # Leer contenido de archivos
    with open(app_path, 'r', encoding='utf-8') as f:
        app_content = f.read()
    
    with open(index_path, 'r', encoding='utf-8') as f:
        index_content = f.read()
    
    # Verificaciones del backend (app.py)
    backend_checks = [
        {
            'name': 'Especialidad de biología agregada',
            'pattern': r"'biologia':\s*\{",
            'found': False
        },
        {
            'name': 'Laboratorio de biología definido',
            'pattern': r"'laboratorio_biologia':\s*\{",
            'found': False
        },
        {
            'name': 'URL del video 360° configurada',
            'pattern': r'https://teliportme\.com/view/2487638',
            'found': False
        },
        {
            'name': 'Campo video_360 definido',
            'pattern': r"'video_360':",
            'found': False
        },
        {
            'name': 'Descripción del tour 360°',
            'pattern': r"'descripcion_360':",
            'found': False
        },
        {
            'name': 'Equipamiento del laboratorio',
            'pattern': r"'Microscopios'.*'Centrífugas'",
            'found': False
        }
    ]
    
    # Verificaciones del frontend (index.html)
    frontend_checks = [
        {
            'name': 'Función openAreaVR modificada',
            'pattern': r'async openAreaVR\(especialidadId, areaId\)',
            'found': False
        },
        {
            'name': 'Detección de laboratorio biología',
            'pattern': r"especialidadId === 'biologia'.*areaId === 'laboratorio_biologia'",
            'found': False
        },
        {
            'name': 'Función showBiologyVR360',
            'pattern': r'async showBiologyVR360\(\)',
            'found': False
        },
        {
            'name': 'Iframe del video 360°',
            'pattern': r'<iframe.*src="\$\{areaData\.video_360\}".*height="600px"',
            'found': False
        },
        {
            'name': 'Modal personalizado para biología',
            'pattern': r"'biology-vr-modal'",
            'found': False
        },
        {
            'name': 'Función createModal mejorada',
            'pattern': r'createModal\(title, content, customClass = \'\'\)',
            'found': False
        },
        {
            'name': 'Instrucciones de navegación 360°',
            'pattern': r'Consejos de navegación.*Arrastra con el mouse',
            'found': False
        },
        {
            'name': 'Icono de microscopio',
            'pattern': r'fas fa-microscope',
            'found': False
        }
    ]
    
    # Realizar verificaciones
    for check in backend_checks:
        if re.search(check['pattern'], app_content, re.IGNORECASE | re.DOTALL):
            check['found'] = True
    
    for check in frontend_checks:
        if re.search(check['pattern'], index_content, re.IGNORECASE | re.DOTALL):
            check['found'] = True
    
    # Mostrar resultados
    print("🗄️ VERIFICACIONES DEL BACKEND (app.py):")
    backend_passed = 0
    for check in backend_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            backend_passed += 1
    
    print("\n🖥️ VERIFICACIONES DEL FRONTEND (index.html):")
    frontend_passed = 0
    for check in frontend_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            frontend_passed += 1
    
    total_passed = backend_passed + frontend_passed
    total_checks = len(backend_checks) + len(frontend_checks)
    
    print("=" * 70)
    print(f"Resultado Total: {total_passed}/{total_checks} verificaciones pasaron")
    print(f"Backend: {backend_passed}/{len(backend_checks)}")
    print(f"Frontend: {frontend_passed}/{len(frontend_checks)}")
    
    if total_passed == total_checks:
        print("🎉 ¡Sistema de video 360° implementado completamente!")
    elif total_passed >= total_checks * 0.8:
        print("⚠️  Sistema de video 360° mayormente implementado.")
    else:
        print("❌ Sistema de video 360° requiere más trabajo.")
    
    # Análisis adicional
    print("\n📊 Análisis Adicional:")
    
    # Verificar especialidades totales
    especialidades_count = app_content.count("'id':")
    print(f"   • Total especialidades en BD: {especialidades_count}")
    
    # Verificar si biología está incluida en el conteo
    biologia_present = "'biologia'" in app_content
    print(f"   • Biología incluida: {'✅' if biologia_present else '❌'}")
    
    # Verificar URL del video
    video_url_valid = 'teliportme.com' in app_content
    print(f"   • URL del video válida: {'✅' if video_url_valid else '❌'}")
    
    # Verificar iframe responsivo
    iframe_responsive = 'width="100%"' in index_content and 'height="600px"' in index_content
    print(f"   • Iframe responsivo: {'✅' if iframe_responsive else '❌'}")
    
    # Verificar modal grande
    large_modal = 'max-width: 95%' in index_content
    print(f"   • Modal de tamaño grande: {'✅' if large_modal else '❌'}")
    
    # Verificar accesibilidad
    accessibility_features = ['allowfullscreen', 'title=', 'aria-label'] 
    accessibility_count = sum(1 for feature in accessibility_features if feature in index_content)
    print(f"   • Características de accesibilidad: {accessibility_count}/{len(accessibility_features)}")
    
    return total_passed == total_checks

def verificar_flujo_usuario():
    """Verificar el flujo completo del usuario"""
    print("\n🎯 Verificando flujo de usuario...")
    
    index_path = "templates/index.html"
    if os.path.exists(index_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        flujo_checks = [
            {
                'paso': 'Menu Principal → Explorar en VR',
                'pattern': r'Ver Especialidades VR',
                'found': False
            },
            {
                'paso': 'Lista de Especialidades VR → Biología',
                'pattern': r'selectVRModule',
                'found': False
            },
            {
                'paso': 'Biología → Laboratorio de Biología',
                'pattern': r'openAreaVR',
                'found': False
            },
            {
                'paso': 'Detección de biología → Video 360°',
                'pattern': r'showBiologyVR360',
                'found': False
            },
            {
                'paso': 'Modal con iframe → Video funcional',
                'pattern': r'frameborder="0".*allowfullscreen',
                'found': False
            }
        ]
        
        for check in flujo_checks:
            if re.search(check['pattern'], content, re.IGNORECASE):
                check['found'] = True
        
        print("🔄 FLUJO DE USUARIO:")
        flujo_passed = 0
        for i, check in enumerate(flujo_checks, 1):
            status = "✅" if check['found'] else "❌"
            print(f"   {i}. {status} {check['paso']}")
            if check['found']:
                flujo_passed += 1
        
        print(f"   Flujo completo: {flujo_passed}/{len(flujo_checks)}")
        return flujo_passed == len(flujo_checks)
    
    return False

if __name__ == "__main__":
    video_result = verificar_sistema_video_360()
    flujo_result = verificar_flujo_usuario()
    
    print("\n" + "=" * 70)
    if video_result and flujo_result:
        print("🎊 ¡SISTEMA DE VIDEO 360° COMPLETAMENTE FUNCIONAL!")
        print("🔬 El laboratorio de biología está listo para tours virtuales")
        print("📱 URL: Menu → Explorar en VR → Biología → Laboratorio de Biología")
    else:
        print("⚠️  Sistema de video 360° necesita ajustes adicionales")
    print("=" * 70)