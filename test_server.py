#!/usr/bin/env python3
from flask import Flask
from network_utils import get_lan_ip

# Crear aplicación simple
app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Test CETIS 1 - Conectividad Móvil</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; text-align: center; }
            .success { color: green; font-size: 24px; }
            .info { background: #e3f2fd; padding: 15px; border-radius: 8px; margin: 20px 0; }
        </style>
    </head>
    <body>
        <h1 class="success">✅ ¡CONEXIÓN EXITOSA!</h1>
        <p>El servidor CETIS 1 está funcionando correctamente desde tu celular.</p>
        
        <div class="info">
            <h3>📱 Información de Conectividad</h3>
            <p>Estás accediendo desde: <strong>Dispositivo Móvil</strong></p>
            <p>Puerto del servidor: <strong>8080</strong></p>
            <p>Estado: <strong>Conectado y funcionando</strong></p>
        </div>
        
        <a href="/" style="display: inline-block; background: #2196f3; color: white; padding: 15px 25px; text-decoration: none; border-radius: 8px; margin: 10px;">
            🔄 Recargar Página
        </a>
    </body>
    </html>
    '''

if __name__ == '__main__':
    print("🚀 Servidor de prueba CETIS 1 iniciando...")
    lan_ip = get_lan_ip()
    if lan_ip:
        print("📱 URL para celular: http://{}:8080".format(lan_ip))
    else:
        print("📱 IP de red no detectada; consulta 'ipconfig'.")
    print("💻 URL para PC: http://127.0.0.1:8080")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=8080)