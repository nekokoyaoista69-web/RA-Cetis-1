#!/usr/bin/env python3
"""
Script de verificación rápida para los botones VR/AR añadidos
"""

import os
import re
import sys

def verificar_templates():
    """Verifica que los templates tengan los botones VR/AR correctos"""
    print("🔍 Verificando templates...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Buscar botones VR/AR
    botones_encontrados = []
    
    # Buscar botón VR por área
    if 'onclick="navigation.openAreaVR(' in content:
        botones_encontrados.append("✅ Botón VR por área")
    else:
        botones_encontrados.append("❌ Botón VR por área")
    
    # Buscar botón AR por área
    if 'onclick="navigation.startARForArea(' in content:
        botones_encontrados.append("✅ Botón AR por área")
    else:
        botones_encontrados.append("❌ Botón AR por área")
    
    # Buscar botón VR por especialidad
    if 'onclick="navigation.openSpecialtyVR(' in content:
        botones_encontrados.append("✅ Botón VR por especialidad")
    else:
        botones_encontrados.append("❌ Botón VR por especialidad")
    
    # Buscar botón AR por especialidad
    if 'onclick="navigation.startARForSpecialty(' in content:
        botones_encontrados.append("✅ Botón AR por especialidad")
    else:
        botones_encontrados.append("❌ Botón AR por especialidad")
    
    for boton in botones_encontrados:
        print(f"  {boton}")
    
    return all("✅" in b for b in botones_encontrados)

def verificar_funciones_js():
    """Verifica que las funciones JavaScript estén implementadas"""
    print("\n🔍 Verificando funciones JavaScript...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    funciones_encontradas = []
    
    # Buscar funciones implementadas
    if 'startARForArea(especialidadId, areaId)' in content:
        funciones_encontradas.append("✅ Función startARForArea")
    else:
        funciones_encontradas.append("❌ Función startARForArea")
    
    if 'openSpecialtyVR(especialidadId)' in content:
        funciones_encontradas.append("✅ Función openSpecialtyVR")
    else:
        funciones_encontradas.append("❌ Función openSpecialtyVR")
    
    if 'startARForSpecialty(especialidadId)' in content:
        funciones_encontradas.append("✅ Función startARForSpecialty")
    else:
        funciones_encontradas.append("❌ Función startARForSpecialty")
    
    for funcion in funciones_encontradas:
        print(f"  {funcion}")
    
    return all("✅" in f for f in funciones_encontradas)

def verificar_ar_manager():
    """Verifica que ar-manager.js tenga las modificaciones necesarias"""
    print("\n🔍 Verificando ar-manager.js...")
    
    ar_manager_path = "static/js/ar-manager.js"
    if not os.path.exists(ar_manager_path):
        print("❌ No se encuentra static/js/ar-manager.js")
        return False
    
    with open(ar_manager_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modificaciones = []
    
    # Buscar método launch con options
    if 'launch(options)' in content:
        modificaciones.append("✅ Método launch acepta options")
    else:
        modificaciones.append("❌ Método launch acepta options")
    
    # Buscar requestTarget
    if 'this.requestTarget = options' in content:
        modificaciones.append("✅ Almacena requestTarget")
    else:
        modificaciones.append("❌ Almacena requestTarget")
    
    # Buscar lógica de detección mejorada
    if 'this.requestTarget.tipo ===' in content:
        modificaciones.append("✅ Lógica de detección por tipo")
    else:
        modificaciones.append("❌ Lógica de detección por tipo")
    
    for mod in modificaciones:
        print(f"  {mod}")
    
    return all("✅" in m for m in modificaciones)

def verificar_rutas_backend():
    """Verifica que app.py tenga las rutas necesarias"""
    print("\n🔍 Verificando rutas backend...")
    
    app_path = "app.py"
    if not os.path.exists(app_path):
        print("❌ No se encuentra app.py")
        return False
    
    with open(app_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    rutas = []
    
    # Buscar rutas VR
    if '/vr/tour-completo' in content:
        rutas.append("✅ Ruta VR tour completo")
    else:
        rutas.append("❌ Ruta VR tour completo")
    
    if '/vr/<especialidad_id>/<area_id>' in content:
        rutas.append("✅ Ruta VR por área")
    else:
        rutas.append("❌ Ruta VR por área")
    
    # Buscar API de especialidades
    if '/api/especialidades' in content:
        rutas.append("✅ API especialidades")
    else:
        rutas.append("❌ API especialidades")
    
    for ruta in rutas:
        print(f"  {ruta}")
    
    return all("✅" in r for r in rutas)

def main():
    print("🚀 Verificación Rápida - Botones VR/AR por Especialidad")
    print("=" * 60)
    
    # Cambiar al directorio del proyecto
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    resultados = []
    
    # Ejecutar verificaciones
    resultados.append(verificar_templates())
    resultados.append(verificar_funciones_js())
    resultados.append(verificar_ar_manager())
    resultados.append(verificar_rutas_backend())
    
    # Resumen
    print("\n" + "=" * 60)
    print("📋 RESUMEN DE VERIFICACIÓN")
    print("=" * 60)
    
    total = len(resultados)
    exitosos = sum(resultados)
    
    print(f"Verificaciones exitosas: {exitosos}/{total}")
    print(f"Porcentaje de éxito: {(exitosos/total)*100:.1f}%")
    
    if all(resultados):
        print("\n🎉 ¡Todas las verificaciones pasaron!")
        print("✅ Los botones VR/AR por especialidad están implementados correctamente")
    else:
        print("\n⚠️  Algunas verificaciones fallaron")
        print("🔧 Revisa los elementos marcados con ❌")
    
    return all(resultados)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)