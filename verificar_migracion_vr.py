#!/usr/bin/env python3
"""
Script de verificación - Especialidades movidas a "Explorar en VR"
"""

import os
import re

def verificar_cambios_menu():
    """Verifica que el menú principal tenga los cambios correctos"""
    print("🔍 Verificando cambios en el menú principal...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    cambios = []
    
    # Verificar nuevo título "Explorar en VR"
    if '<h3>Explorar en VR</h3>' in content:
        cambios.append("✅ Título 'Explorar en VR' actualizado")
    else:
        cambios.append("❌ Título 'Explorar en VR' no encontrado")
    
    # Verificar nuevo subtítulo
    if 'Especialidades en Realidad Virtual' in content:
        cambios.append("✅ Subtítulo VR actualizado")
    else:
        cambios.append("❌ Subtítulo VR no encontrado")
    
    # Verificar botón "Ver Especialidades VR"
    if 'Ver Especialidades VR' in content:
        cambios.append("✅ Botón 'Ver Especialidades VR' presente")
    else:
        cambios.append("❌ Botón 'Ver Especialidades VR' no encontrado")
    
    # Verificar nuevo menú "Información General"
    if '<h3>Información General</h3>' in content:
        cambios.append("✅ Menú 'Información General' creado")
    else:
        cambios.append("❌ Menú 'Información General' no encontrado")
    
    # Verificar "Mapa del Campus"
    if '<h3>Mapa del Campus</h3>' in content:
        cambios.append("✅ 'Mapa del Campus' actualizado")
    else:
        cambios.append("❌ 'Mapa del Campus' no encontrado")
    
    for cambio in cambios:
        print(f"  {cambio}")
    
    return all("✅" in c for c in cambios)

def verificar_funciones_js():
    """Verifica que las nuevas funciones JavaScript estén implementadas"""
    print("\n🔍 Verificando nuevas funciones JavaScript...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    funciones = []
    
    # Verificar función showVRSpecialties
    if 'showVRSpecialties()' in content:
        funciones.append("✅ Función showVRSpecialties() implementada")
    else:
        funciones.append("❌ Función showVRSpecialties() no encontrada")
    
    # Verificar función selectVRModule
    if 'selectVRModule(moduleId)' in content:
        funciones.append("✅ Función selectVRModule() implementada")
    else:
        funciones.append("❌ Función selectVRModule() no encontrada")
    
    # Verificar función showPlantelInfo
    if 'showPlantelInfo()' in content:
        funciones.append("✅ Función showPlantelInfo() implementada")
    else:
        funciones.append("❌ Función showPlantelInfo() no encontrada")
    
    # Verificar navegación actualizada
    if 'Ver Especialidades VR' in content and 'this.showVRSpecialties()' in content:
        funciones.append("✅ Navegación VR conectada")
    else:
        funciones.append("❌ Navegación VR no conectada")
    
    for funcion in funciones:
        print(f"  {funcion}")
    
    return all("✅" in f for f in funciones)

def verificar_interfaz_vr():
    """Verifica que la interfaz VR tenga el enfoque correcto"""
    print("\n🔍 Verificando interfaz VR especializada...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    elementos_vr = []
    
    # Verificar modal VR especializada
    if '🥽 Especialidades en Realidad Virtual' in content:
        elementos_vr.append("✅ Modal VR especializada")
    else:
        elementos_vr.append("❌ Modal VR especializada")
    
    # Verificar iconos VR en las tarjetas
    if 'fas fa-vr-cardboard' in content and 'Realidad Virtual' in content:
        elementos_vr.append("✅ Iconos VR en tarjetas")
    else:
        elementos_vr.append("❌ Iconos VR en tarjetas")
    
    # Verificar botones "Explorar VR" por área
    if 'Explorar VR' in content and 'onclick="navigation.openAreaVR(' in content:
        elementos_vr.append("✅ Botones 'Explorar VR' por área")
    else:
        elementos_vr.append("❌ Botones 'Explorar VR' por área")
    
    # Verificar texto VR en descripciones
    if 'espacios VR' in content:
        elementos_vr.append("✅ Texto VR en descripciones")
    else:
        elementos_vr.append("❌ Texto VR en descripciones")
    
    for elemento in elementos_vr:
        print(f"  {elemento}")
    
    return all("✅" in e for e in elementos_vr)

def main():
    print("🎯 Verificación: Especialidades → Explorar en VR")
    print("=" * 60)
    
    resultados = []
    
    # Ejecutar verificaciones
    resultados.append(verificar_cambios_menu())
    resultados.append(verificar_funciones_js())
    resultados.append(verificar_interfaz_vr())
    
    # Resumen
    print("\n" + "=" * 60)
    print("📋 RESUMEN DE VERIFICACIÓN")
    print("=" * 60)
    
    total = len(resultados)
    exitosos = sum(resultados)
    
    print(f"Verificaciones exitosas: {exitosos}/{total}")
    print(f"Porcentaje de éxito: {(exitosos/total)*100:.1f}%")
    
    if all(resultados):
        print("\n🎉 ¡Migración completada exitosamente!")
        print("✅ Las especialidades ahora están en 'Explorar en VR'")
        print("✅ La interfaz está enfocada en Realidad Virtual")
        print("✅ Se agregó información general del plantel")
    else:
        print("\n⚠️  Algunas verificaciones fallaron")
        print("🔧 Revisa los elementos marcados con ❌")
    
    print("\n🎮 NUEVA ESTRUCTURA DEL MENÚ:")
    print("  1. Explorar en AR - Realidad Aumentada")
    print("  2. Explorar en VR - Especialidades en Realidad Virtual ⭐")
    print("  3. Información General - Datos del plantel")
    print("  4. Mapa del Campus - Vista completa del plantel")
    
    return all(resultados)

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)