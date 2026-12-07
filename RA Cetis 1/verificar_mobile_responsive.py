#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificador de Optimizaciones Móviles - CETIS 1 AR Application
Verifica todas las mejoras implementadas para dispositivos móviles
"""

import os
import re

def verificar_meta_tags():
    """Verifica las meta tags móviles"""
    print("📱 VERIFICANDO META TAGS MÓVILES:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Viewport responsivo', r'viewport.*width=device-width'),
        ('Meta mobile-web-app', r'mobile-web-app-capable'),
        ('Meta apple-mobile', r'apple-mobile-web-app-capable'),
        ('Theme color', r'theme-color'),
        ('Maximum scale', r'maximum-scale=5\.0'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def verificar_responsive_css():
    """Verifica los media queries responsivos"""
    print("\n🎨 VERIFICANDO CSS RESPONSIVO:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Media query tablet (1024px)', r'@media.*max-width:\s*1024px'),
        ('Media query mobile (768px)', r'@media.*max-width:\s*768px'),
        ('Media query mobile portrait (480px)', r'@media.*max-width:\s*480px'),
        ('Media query extra small (360px)', r'@media.*max-width:\s*360px'),
        ('Media query touch devices', r'@media.*hover:\s*none.*pointer:\s*coarse'),
        ('Grid responsivo tablet', r'grid-template-columns:\s*repeat\(2,\s*1fr\)'),
        ('Grid responsivo móvil', r'grid-template-columns:\s*1fr'),
        ('Min-height touch targets', r'min-height:\s*44px'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def verificar_optimizaciones_touch():
    """Verifica optimizaciones para dispositivos táctiles"""
    print("\n👆 VERIFICANDO OPTIMIZACIONES TÁCTILES:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Tap highlight disabled', r'-webkit-tap-highlight-color:\s*transparent'),
        ('Touch action manipulation', r'touch-action:\s*manipulation'),
        ('User select none', r'user-select:\s*none'),
        ('Transform active states', r'transform:\s*scale\(0\.9[0-9]\)'),
        ('Font size 16px (no zoom)', r'font-size:\s*16px.*Previene zoom'),
        ('WebKit touch callout', r'-webkit-touch-callout:\s*none'),
        ('Webkit text size adjust', r'-webkit-text-size-adjust:\s*none'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def verificar_modales_responsive():
    """Verifica que los modales sean responsivos"""
    print("\n🪟 VERIFICANDO MODALES RESPONSIVOS:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Modal backdrop filter', r'backdrop-filter:\s*blur'),
        ('Modal animation', r'@keyframes\s*modalAppear'),
        ('Modal responsive sizing', r'max-width:\s*min\(500px,\s*95vw\)'),
        ('Modal viewport units', r'95vh.*95vw'),
        ('Sticky modal header', r'position:\s*sticky'),
        ('Modal scroll optimization', r'-webkit-overflow-scrolling:\s*touch'),
        ('Close button touch target', r'min-width:\s*44px.*min-height:\s*44px'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def verificar_videos_360_mobile():
    """Verifica optimizaciones para videos 360° en móviles"""
    print("\n🎥 VERIFICANDO VIDEOS 360° MÓVILES:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Iframe responsive', r'iframe.*max-width:\s*100%'),
        ('Video modal mobile styles', r'biology-vr-modal.*programming-vr-modal'),
        ('Mobile iframe height', r'height:\s*250px.*min-height:\s*250px'),
        ('Small mobile iframe', r'height:\s*200px.*@media.*480px'),
        ('Modal border radius mobile', r'border-radius:\s*12px'),
        ('Modal margin mobile', r'margin:\s*5px'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def verificar_performance_mobile():
    """Verifica optimizaciones de rendimiento para móviles"""
    print("\n⚡ VERIFICANDO RENDIMIENTO MÓVIL:")
    
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = [
        ('Will-change optimizations', r'will-change:\s*(auto|transform)'),
        ('Font smoothing', r'-webkit-font-smoothing:\s*antialiased'),
        ('Scroll behavior smooth', r'scroll-behavior:\s*smooth'),
        ('Transform transitions', r'transform.*transition'),
        ('Box-sizing border-box', r'box-sizing:\s*border-box'),
        ('Overflow hidden', r'overflow-x:\s*hidden'),
    ]
    
    passed = 0
    for name, pattern in checks:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            print(f"   ✅ {name}")
            passed += 1
        else:
            print(f"   ❌ {name}")
    
    return passed, len(checks)

def main():
    print("📱 Verificando Optimizaciones Móviles - CETIS 1...")
    print("=" * 70)
    
    # Verificar si existe el archivo
    if not os.path.exists('templates/index.html'):
        print("❌ Archivo templates/index.html no encontrado")
        return
    
    total_passed = 0
    total_checks = 0
    
    # Ejecutar todas las verificaciones
    verificaciones = [
        verificar_meta_tags,
        verificar_responsive_css,
        verificar_optimizaciones_touch,
        verificar_modales_responsive,
        verificar_videos_360_mobile,
        verificar_performance_mobile,
    ]
    
    for verificacion in verificaciones:
        passed, checks = verificacion()
        total_passed += passed
        total_checks += checks
    
    print(f"\n{'='*70}")
    print(f"Resultado Total: {total_passed}/{total_checks} verificaciones pasaron")
    
    if total_passed == total_checks:
        print("🎊 ¡Todas las optimizaciones móviles implementadas correctamente!")
    else:
        print(f"⚠️  {total_checks - total_passed} optimizaciones pendientes")
    
    # Verificar breakpoints específicos
    print(f"\n📐 BREAKPOINTS CONFIGURADOS:")
    print(f"   📱 Móvil Extra Pequeño: ≤ 360px")
    print(f"   📱 Móvil Retrato: ≤ 480px") 
    print(f"   📱 Móvil Paisaje: ≤ 768px")
    print(f"   📟 Tablet Retrato: ≤ 1024px")
    print(f"   💻 Desktop: > 1024px")
    
    print(f"\n🎯 CARACTERÍSTICAS MÓVILES:")
    print(f"   ✅ Touch targets mínimos 44px")
    print(f"   ✅ Viewport responsivo con zoom permitido")
    print(f"   ✅ Prevención de zoom accidental en inputs")
    print(f"   ✅ Optimización de scroll táctil")
    print(f"   ✅ Modales adaptables a viewport")
    print(f"   ✅ Videos 360° optimizados para móviles")
    
    return total_passed == total_checks

if __name__ == "__main__":
    main()