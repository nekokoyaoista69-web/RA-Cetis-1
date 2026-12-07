#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de inicio del servidor CETIS 1 - Configuración móvil
Inicia el servidor Flask con optimizaciones para acceso móvil
"""
import os
import sys
import subprocess
from network_utils import get_lan_ip

def iniciar_servidor():
    print("🚀 Iniciando servidor CETIS 1...")
    print("=" * 50)
    
    # Verificar que existe app.py
    if not os.path.exists('app.py'):
        print("❌ Error: No se encontró app.py")
        return
    
    print("📱 DIRECCIONES PARA ACCESO MÓVIL:")
    print("   Local (PC):     http://127.0.0.1:8080")
    lan_ip = get_lan_ip()
    if lan_ip:
        print("   Red (Celular):  http://{}:8080".format(lan_ip))
    else:
        print("   Red (Celular):  No detectada; consulta 'ipconfig'.")
    print("=" * 50)
    print("💡 CONSEJOS DE CONEXIÓN:")
    print("   • Asegúrate de que tu celular esté en la misma WiFi")
    print("   • Permite Python en el firewall para redes privadas si lo solicita Windows")
    print("   • En el celular, usa cualquier navegador web")
    print("=" * 50)
    
    try:
        # Importar y ejecutar la aplicación
        import app
        print("✅ Aplicación cargada correctamente")
        print("🌐 Servidor iniciado y disponible...")
        app.app.run(debug=True, host='0.0.0.0', port=8080)
        
    except ImportError as e:
        print(f"❌ Error importando la aplicación: {e}")
        # Intentar ejecutar directamente
        os.system('python app.py')
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    iniciar_servidor()