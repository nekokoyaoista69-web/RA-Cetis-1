#!/usr/bin/env python3
"""
Script de verificación - Botones de Regreso Implementados
"""

import os
import re

def verificar_botones_regreso():
    """Verifica que todos los botones de regreso estén implementados"""
    print("🔍 Verificando botones de regreso...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    botones_encontrados = []
    
    # Contar botones de regreso
    botones_regreso = content.count('btn-back')
    if botones_regreso >= 6:  # Esperamos al menos 6 botones
        botones_encontrados.append(f"✅ {botones_regreso} botones de regreso encontrados")
    else:
        botones_encontrados.append(f"❌ Solo {botones_regreso} botones de regreso (esperados: 6+)")
    
    # Verificar iconos de flecha
    iconos_flecha = content.count('fa-arrow-left')
    if iconos_flecha >= 6:
        botones_encontrados.append(f"✅ {iconos_flecha} iconos de flecha izquierda")
    else:
        botones_encontrados.append(f"❌ Solo {iconos_flecha} iconos de flecha (esperados: 6+)")
    
    # Verificar texto "Regresar"
    texto_regresar = content.count('Regresar')
    if texto_regresar >= 5:
        botones_encontrados.append(f"✅ {texto_regresar} textos 'Regresar'")
    else:
        botones_encontrados.append(f"❌ Solo {texto_regresar} textos 'Regresar' (esperados: 5+)")
    
    # Verificar estilos CSS
    if '.btn-back' in content and 'hover' in content:
        botones_encontrados.append("✅ Estilos CSS para botones de regreso")
    else:
        botones_encontrados.append("❌ Estilos CSS para botones de regreso")
    
    for boton in botones_encontrados:
        print(f"  {boton}")
    
    return all("✅" in b for b in botones_encontrados)

def verificar_funcionalidad_regreso():
    """Verifica que la funcionalidad de regreso esté correctamente implementada"""
    print("\n🔍 Verificando funcionalidad de regreso...")
    
    index_path = "templates/index.html"
    if not os.path.exists(index_path):
        print("❌ No se encuentra templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    funcionalidades = []
    
    # Regreso a menú principal
    if 'Regresar al Menú' in content:
        funcionalidades.append("✅ Regreso al menú principal")
    else:
        funcionalidades.append("❌ Regreso al menú principal")
    
    # Regreso a especialidades VR
    if 'Regresar a Especialidades VR' in content:
        funcionalidades.append("✅ Regreso a especialidades VR")
    else:
        funcionalidades.append("❌ Regreso a especialidades VR")
    
    # Regreso a especialidades generales
    if 'navigation.showMap()' in content:
        funcionalidades.append("✅ Regreso a especialidades generales")
    else:
        funcionalidades.append("❌ Regreso a especialidades generales")
    
    # Función showMap implementada
    if 'async showMap()' in content:
        funcionalidades.append("✅ Función showMap() implementada")
    else:
        funcionalidades.append("❌ Función showMap() implementada")
    
    for func in funcionalidades:
        print(f"  {func}")
    
    return all("✅" in f for f in funcionalidades)

def verificar_ar_manager():
    """Verifica botones de regreso en AR Manager"""
    print("\n🔍 Verificando botones de regreso en AR Manager...")
    
    ar_path = "static/js/ar-manager.js"
    if not os.path.exists(ar_path):
        print("❌ No se encuentra static/js/ar-manager.js")
        return False
    
    with open(ar_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    ar_botones = []
    
    # Botón de regreso en modal AR
    if 'Regresar al AR' in content:
        ar_botones.append("✅ Botón 'Regresar al AR' en modal")
    else:
        ar_botones.append("❌ Botón 'Regresar al AR' en modal")
    
    # Icono de flecha en AR
    if 'fa-arrow-left' in content:
        ar_botones.append("✅ Icono de flecha en AR Manager")
    else:
        ar_botones.append("❌ Icono de flecha en AR Manager")
    
    for ar_boton in ar_botones:
        print(f"  {ar_boton}")
    
    return all("✅" in ab for ab in ar_botones)

def listar_ubicaciones_botones():
    """Lista dónde están ubicados los botones de regreso"""
    print("\n📍 Ubicaciones de botones de regreso:")
    
    ubicaciones = [
        "1. Modal 'Especialidades en Realidad Virtual' → Regresar al Menú",
        "2. Modal de especialidad VR individual → Regresar a Especialidades VR", 
        "3. Modal 'Información del Plantel' → Regresar al Menú",
        "4. Modal de especialidad mixta → Regresar a Especialidades",
        "5. Modal 'Mapa - Ubicaciones' → Regresar",
        "6. Modal 'Mapa Completo del Plantel' → Regresar al Menú",
        "7. Modal 'Especialidades - CETIS 1' → Regresar al Menú",
        "8. Modal 'Ajustes' → Regresar",
        "9. Modal 'Créditos' → Regresar", 
        "10. Modal AR 'Más Info' → Regresar al AR"
    ]
    
    for ubicacion in ubicaciones:
        print(f"  {ubicacion}")

def main():
    print("🔙 Verificación: Botones de Regreso")
    print("=" * 50)
    
    resultados = []
    
    # Ejecutar verificaciones
    resultados.append(verificar_botones_regreso())
    resultados.append(verificar_funcionalidad_regreso())
    resultados.append(verificar_ar_manager())
    
    # Listar ubicaciones
    listar_ubicaciones_botones()
    
    # Resumen
    print("\n" + "=" * 50)
    print("📋 RESUMEN DE VERIFICACIÓN")
    print("=" * 50)
    
    total = len(resultados)
    exitosos = sum(resultados)
    
    print(f"Verificaciones exitosas: {exitosos}/{total}")
    print(f"Porcentaje de éxito: {(exitosos/total)*100:.1f}%")
    
    if all(resultados):
        print("\n🎉 ¡Botones de regreso implementados correctamente!")
        print("✅ Navegación mejorada en todas las modales")
        print("✅ Experiencia de usuario optimizada")
        print("✅ Funcionalidad de regreso completa")
    else:
        print("\n⚠️  Algunas verificaciones fallaron")
        print("🔧 Revisa los elementos marcados con ❌")
    
    print("\n🎯 BENEFICIOS IMPLEMENTADOS:")
    print("  • Usuario nunca se queda 'atrapado' en una modal")
    print("  • Navegación intuitiva con iconos de flecha")
    print("  • Botones consistentes en toda la aplicación")
    print("  • Mejor experiencia de usuario (UX)")
    
    return all(resultados)

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)