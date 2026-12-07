#!/usr/bin/env python3
"""
Verificación de la implementación del video 360° en programación
"""

import re
import os

def verificar_programacion_360():
    print("💻 Verificando implementación del video 360° - Laboratorio de Programación...")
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
            'name': 'Especialidad de programación existente',
            'pattern': r"'programacion':\s*\{",
            'found': False
        },
        {
            'name': 'Laboratorio de cómputo 1 actualizado',
            'pattern': r"'laboratorio_computo_1':\s*\{",
            'found': False
        },
        {
            'name': 'URL del video 360° programación',
            'pattern': r'https://teliportme\.com/view/2488011',
            'found': False
        },
        {
            'name': 'Campo video_360 en programación',
            'pattern': r"'video_360':\s*'https://teliportme\.com/view/2488011'",
            'found': False
        },
        {
            'name': 'Descripción del tour 360° programación',
            'pattern': r'Tour virtual 360° del laboratorio de programación',
            'found': False
        },
        {
            'name': 'Equipamiento actualizado',
            'pattern': r"'Computadoras HP'.*'Servidores'.*'Proyectores interactivos'",
            'found': False
        }
    ]
    
    # Verificaciones del frontend (index.html)
    frontend_checks = [
        {
            'name': 'Detección de laboratorio programación',
            'pattern': r"especialidadId === 'programacion'.*areaId === 'laboratorio_computo_1'",
            'found': False
        },
        {
            'name': 'Función showProgrammingVR360',
            'pattern': r'async showProgrammingVR360\(\)',
            'found': False
        },
        {
            'name': 'Modal de programación con video',
            'pattern': r'Laboratorio de Programación - Tour Virtual 360°',
            'found': False
        },
        {
            'name': 'Iframe con URL de programación',
            'pattern': r'<iframe.*src="\$\{areaData\.video_360\}".*height="600px"',
            'found': False
        },
        {
            'name': 'Clase personalizada programming-vr-modal',
            'pattern': r"'programming-vr-modal'",
            'found': False
        },
        {
            'name': 'Icono de código en modal',
            'pattern': r'fas fa-code',
            'found': False
        },
        {
            'name': 'Color específico de programación',
            'pattern': r'#4ECDC4',
            'found': False
        },
        {
            'name': 'Lista de aprendizajes',
            'pattern': r'¿Qué aprenderás aquí\?',
            'found': False
        },
        {
            'name': 'Modal grande para programación',
            'pattern': r'programming-vr-modal',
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
        print("🎉 ¡Video 360° de programación implementado completamente!")
    elif total_passed >= total_checks * 0.8:
        print("⚠️  Video 360° de programación mayormente implementado.")
    else:
        print("❌ Video 360° de programación requiere más trabajo.")
    
    return total_passed == total_checks

def verificar_ambos_videos():
    """Verificar que ambos videos 360° estén funcionando"""
    print("\n🎯 Verificando ambos videos 360° (Biología + Programación)...")
    
    index_path = "templates/index.html"
    app_path = "app.py"
    
    if os.path.exists(index_path) and os.path.exists(app_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            index_content = f.read()
        with open(app_path, 'r', encoding='utf-8') as f:
            app_content = f.read()
        
        videos_checks = [
            {
                'laboratorio': 'Biología',
                'url_pattern': r'2487638',
                'found': False
            },
            {
                'laboratorio': 'Programación',
                'url_pattern': r'2488011',
                'found': False
            }
        ]
        
        for check in videos_checks:
            if re.search(check['url_pattern'], app_content):
                check['found'] = True
        
        print("🎥 VIDEOS 360° CONFIGURADOS:")
        videos_passed = 0
        for check in videos_checks:
            status = "✅" if check['found'] else "❌"
            print(f"   {status} {check['laboratorio']}: ID {check['url_pattern']}")
            if check['found']:
                videos_passed += 1
        
        # Verificar funciones específicas
        functions_checks = [
            {
                'name': 'showBiologyVR360()',
                'pattern': r'showBiologyVR360\(\)',
                'found': False
            },
            {
                'name': 'showProgrammingVR360()',
                'pattern': r'showProgrammingVR360\(\)',
                'found': False
            }
        ]
        
        for check in functions_checks:
            if re.search(check['pattern'], index_content):
                check['found'] = True
        
        print("\n⚙️ FUNCIONES DE VIDEO 360°:")
        functions_passed = 0
        for check in functions_checks:
            status = "✅" if check['found'] else "❌"
            print(f"   {status} {check['name']}")
            if check['found']:
                functions_passed += 1
        
        total_videos = videos_passed + functions_passed
        max_videos = len(videos_checks) + len(functions_checks)
        
        print(f"\n   Total implementado: {total_videos}/{max_videos}")
        return total_videos == max_videos
    
    return False

if __name__ == "__main__":
    programacion_result = verificar_programacion_360()
    videos_result = verificar_ambos_videos()
    
    print("\n" + "=" * 70)
    if programacion_result and videos_result:
        print("🎊 ¡SISTEMA COMPLETO DE VIDEOS 360° FUNCIONAL!")
        print("🔬 Biología: https://teliportme.com/view/2487638")
        print("💻 Programación: https://teliportme.com/view/2488011")
        print("📱 Ambos videos disponibles en exploración VR")
    else:
        print("⚠️  Sistema de videos 360° necesita ajustes")
    print("=" * 70)