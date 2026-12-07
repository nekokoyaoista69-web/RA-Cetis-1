#!/usr/bin/env python3
"""
Verificación de la implementación del sistema de voz (TTS)
"""

import re
import os

def verificar_sistema_voz():
    print("🔊 Verificando implementación del sistema de voz (TTS)...")
    print("=" * 60)
    
    index_path = "templates/index.html"
    
    if not os.path.exists(index_path):
        print("❌ Error: No se encuentra el archivo templates/index.html")
        return False
    
    with open(index_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificaciones del sistema de voz
    voice_checks = [
        {
            'name': 'Inicialización de speechSynthesis',
            'pattern': r'this\.speechSynthesis = window\.speechSynthesis',
            'found': False
        },
        {
            'name': 'Función initVoices()',
            'pattern': r'initVoices\(\)',
            'found': False
        },
        {
            'name': 'Función speak() con parámetros',
            'pattern': r'speak\(text, options = \{\}\)',
            'found': False
        },
        {
            'name': 'Función stopSpeaking()',
            'pattern': r'stopSpeaking\(\)',
            'found': False
        },
        {
            'name': 'Función toggleSpeech()',
            'pattern': r'toggleSpeech\(text\)',
            'found': False
        },
        {
            'name': 'Función updateSpeechButton()',
            'pattern': r'updateSpeechButton\(isReading\)',
            'found': False
        },
        {
            'name': 'Botones de voz en especialidades',
            'pattern': r'class="speech-btn"',
            'found': False
        },
        {
            'name': 'Botón "Escuchar Resumen"',
            'pattern': r'Escuchar Resumen',
            'found': False
        },
        {
            'name': 'SpeechSynthesisUtterance',
            'pattern': r'new SpeechSynthesisUtterance\(text\)',
            'found': False
        },
        {
            'name': 'Eventos onstart, onend, onerror',
            'pattern': r'utterance\.onstart.*utterance\.onend.*utterance\.onerror',
            'found': False
        }
    ]
    
    # Verificaciones de estilos CSS
    css_checks = [
        {
            'name': 'Estilos .speech-btn',
            'pattern': r'\.speech-btn \{',
            'found': False
        },
        {
            'name': 'Efecto hover para botones de voz',
            'pattern': r'\.speech-btn:hover',
            'found': False
        },
        {
            'name': 'Animación pulse',
            'pattern': r'@keyframes pulse',
            'found': False
        },
        {
            'name': 'Clase .speaking',
            'pattern': r'\.speaking',
            'found': False
        }
    ]
    
    all_checks = voice_checks + css_checks
    
    # Realizar verificaciones
    for check in all_checks:
        if re.search(check['pattern'], content, re.IGNORECASE | re.DOTALL):
            check['found'] = True
    
    # Mostrar resultados
    print("📋 VERIFICACIONES FUNCIONALES:")
    voice_passed = 0
    for check in voice_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            voice_passed += 1
    
    print("\n🎨 VERIFICACIONES DE ESTILOS:")
    css_passed = 0
    for check in css_checks:
        status = "✅" if check['found'] else "❌"
        print(f"   {status} {check['name']}")
        if check['found']:
            css_passed += 1
    
    total_passed = voice_passed + css_passed
    total_checks = len(all_checks)
    
    print("=" * 60)
    print(f"Resultado Total: {total_passed}/{total_checks} verificaciones pasaron")
    print(f"Funcionalidad: {voice_passed}/{len(voice_checks)}")
    print(f"Estilos CSS: {css_passed}/{len(css_checks)}")
    
    if total_passed == total_checks:
        print("🎉 ¡Sistema de voz implementado completamente!")
    elif total_passed >= total_checks * 0.8:
        print("⚠️  Sistema de voz mayormente implementado.")
    else:
        print("❌ Sistema de voz requiere más trabajo.")
    
    # Análisis adicional
    print("\n📊 Análisis Adicional:")
    
    # Contar botones de voz
    speech_buttons = len(re.findall(r'class="speech-btn"', content))
    print(f"   • Botones de voz encontrados: {speech_buttons}")
    
    # Verificar compatibilidad con navegadores
    web_speech_api = 'window.speechSynthesis' in content
    print(f"   • Web Speech API: {'✅' if web_speech_api else '❌'}")
    
    # Verificar soporte para español
    spanish_voices = 'lang.includes(\'es\')' in content
    print(f"   • Soporte para español: {'✅' if spanish_voices else '❌'}")
    
    # Verificar manejo de errores
    error_handling = 'utterance.onerror' in content
    print(f"   • Manejo de errores: {'✅' if error_handling else '❌'}")
    
    # Verificar accesibilidad
    accessibility = 'title=' in content and 'aria-label' in content or 'Escuchar' in content
    print(f"   • Elementos de accesibilidad: {'✅' if accessibility else '❌'}")
    
    return total_passed == total_checks

if __name__ == "__main__":
    verificar_sistema_voz()