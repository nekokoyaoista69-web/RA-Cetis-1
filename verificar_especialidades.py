#!/usr/bin/env python3
"""
Verificación de la implementación de la sección "Especialidades"
"""

import re
import os

def verificar_especialidades():
    print("🔍 Verificando implementación de la sección Especialidades...")
    print("=" * 60)
    
    index_path = "templates/index.html"
    
    if not os.path.exists(index_path):
        print("❌ Error: No se encuentra el archivo templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificaciones
    checks = [
        {
            'name': 'Item de menú "Especialidades"',
            'pattern': r'<i class="fas fa-graduation-cap"></i>.*?Especialidades',
            'found': False
        },
        {
            'name': 'Descripción del menú',
            'pattern': r'Carreras técnicas y programas educativos',
            'found': False
        },
        {
            'name': 'Botón "Ver Especialidades"',
            'pattern': r'Ver Especialidades',
            'found': False
        },
        {
            'name': 'Caso en handleNavigation',
            'pattern': r"case 'Ver Especialidades':",
            'found': False
        },
        {
            'name': 'Función showSpecialities()',
            'pattern': r'async showSpecialities\(\)',
            'found': False
        },
        {
            'name': 'Modal con título especialidades',
            'pattern': r'🎓 Especialidades Técnicas - CETIS 1',
            'found': False
        },
        {
            'name': 'Botón de regreso',
            'pattern': r'Regresar al Menú',
            'found': False
        },
        {
            'name': 'Enlace a VR desde especialidades',
            'pattern': r'navigation\.showVRSpecialties\(\)',
            'found': False
        }
    ]
    
    # Realizar verificaciones
    for check in checks:
        if re.search(check['pattern'], content, re.IGNORECASE | re.DOTALL):
            check['found'] = True
    
    # Mostrar resultados
    passed = 0
    total = len(checks)
    
    for check in checks:
        status = "✅" if check['found'] else "❌"
        print(f"{status} {check['name']}")
        if check['found']:
            passed += 1
    
    print("=" * 60)
    print(f"Resultado: {passed}/{total} verificaciones pasaron")
    
    if passed == total:
        print("🎉 ¡Implementación completa y exitosa!")
    elif passed >= total * 0.8:
        print("⚠️  Implementación mayormente completa con algunos elementos faltantes.")
    else:
        print("❌ Implementación incompleta. Se requieren más correcciones.")
    
    # Verificaciones adicionales
    print("\n📊 Análisis adicional:")
    
    # Contar especialidades en base de datos
    app_path = "app.py"
    if os.path.exists(app_path):
        with open(app_path, 'r', encoding='utf-8') as f:
            app_content = f.read()
        
        especialidades_count = app_content.count('"color":')
        print(f"   • Especialidades en base de datos: {especialidades_count}")
    
    # Verificar estructura del modal
    modal_sections = [
        "grid-template-columns: repeat(3, 1fr)",  # Header con estadísticas
        "max-height: 500px; overflow-y: auto",   # Área scrolleable
        "border-top: 2px solid #eee"             # Footer con botones
    ]
    
    modal_features = sum(1 for section in modal_sections if section in content)
    print(f"   • Características del modal: {modal_features}/3")
    
    # Verificar estilos de las tarjetas
    card_styles = [
        "specialty-card",
        "linear-gradient(135deg,",
        "border-left: 5px solid",
        "border-radius: 12px"
    ]
    
    card_features = sum(1 for style in card_styles if style in content)
    print(f"   • Estilos de tarjetas: {card_features}/4")
    
    return passed == total

if __name__ == "__main__":
    verificar_especialidades()