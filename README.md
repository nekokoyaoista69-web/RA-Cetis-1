# 🏫 RA-CETIS1 - Sistema de Realidad Aumentada y Virtual

Sistema completo de realidad aumentada y virtual para el Centro de Estudios Tecnológicos Industrial y de Servicios No. 1 (CETIS 1).

## 🚀 Características

- **🔌 Realidad Aumentada**: Exploración del plantel mediante cámara
- **🥽 Tour Virtual**: Recorrido inmersivo con A-Frame
- **🎓 9 Especialidades**: Todas las carreras técnicas del plantel
- **🗺️ Mapas Interactivos**: Navegación por edificios y áreas
- **📱 Responsive**: Compatible con dispositivos móviles
- **🎨 UI Moderna**: Interfaz atractiva con animaciones

## 🏗️ Especialidades Incluidas

1. **⚡ Electricidad** - Instalaciones eléctricas industriales
2. **💻 Programación** - Desarrollo de software
3. **⚙️ Mecatrónica** - Automatización industrial  
4. **🚗 Mantenimiento Automotriz** - Diagnóstico vehicular
5. **🔋 Electromovilidad** - Vehículos eléctricos
6. **🧠 Inteligencia Artificial** - Machine Learning
7. **🛠️ Soporte de Cómputo** - Hardware y redes
8. **🤖 Robótica** - Sistemas automatizados
9. **🌍 Comercio Internacional** - Logística y aduanas

## 📦 Instalación Rápida

### Opción 1: Script Automático
```bash
python setup.py
```

### Opción 2: Manual
```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python app.py
```

## 🎯 Uso

1. **Iniciar servidor**:
   ```bash
   python app.py
   ```

2. **Abrir navegador**:
   ```
   http://localhost:8080
   ```

   Para abrirlo en un celular, usa la dirección `http://<IP-de-la-computadora>:8080` que muestra el servidor. El celular y la computadora deben estar en la misma red Wi-Fi.

3. **Funcionalidades disponibles**:
   - **Explorar en AR**: Active la cámara para ver contenido aumentado
   - **Tour VR**: Recorrido virtual inmersivo
   - **Especialidades**: Información detallada de cada carrera
   - **Mapa de Área**: Navegación por el plantel

## 📋 Estructura del Proyecto

```
RA-CETIS1/
├── app.py                    # Servidor Flask principal
├── requirements.txt          # Dependencias
├── setup.py                 # Script de instalación
├── README.md               # Este archivo
│
├── templates/              # Plantillas HTML
│   ├── index.html         # Página principal
│   ├── vr_tour.html       # Tour virtual
│   ├── vr_view.html       # Vista VR individual
│   └── error.html         # Página de errores
│
├── static/                # Archivos estáticos
│   ├── js/               # JavaScript
│   │   ├── ar-manager.js # Gestor de AR
│   │   └── vr-manager.js # Gestor de VR
│   ├── css/              # Estilos
│   │   └── advanced-styles.css
│   ├── images/           # Imágenes y texturas
│   ├── models/           # Modelos 3D
│   └── sounds/           # Audio ambiental
│
├── config/               # Configuración
│   └── advanced_config.py # Configuración avanzada
│
└── tests/               # Pruebas
    └── test_system.py   # Suite de pruebas
```

## 🔧 API Endpoints

### Información General
- `GET /api/plantel` - Información del plantel
- `GET /api/especialidades` - Lista de especialidades
- `GET /api/mapa/campus` - Mapa completo del campus

### Especialidades
- `GET /api/especialidades/{id}` - Detalles de especialidad
- `GET /api/especialidades/{esp_id}/areas/{area_id}` - Área específica

### Funcionalidades
- `GET /api/buscar?q={query}` - Búsqueda de espacios
- `GET /api/ar/markers` - Marcadores AR

### Rutas VR
- `GET /vr/tour-completo` - Tour virtual completo
- `GET /vr/{especialidad}/{area}` - Vista VR de área específica

## 🧪 Pruebas

```bash
# Ejecutar todas las pruebas
python tests/test_system.py

# Generar reporte
python tests/test_system.py --reporte

# Probar URL específica
python tests/test_system.py --url http://localhost:8080
```

## 🛠️ Desarrollo

### Requisitos
- Python 3.7+
- Flask 2.3+
- Navegador con soporte WebXR (para VR)
- Cámara (para AR)

### Configuración de Desarrollo
```bash
# Modo debug
export FLASK_ENV=development
python app.py

# O directamente
flask --app app.py --debug run
```

### Agregar Nueva Especialidad
1. Editar `ESPECIALIDADES_DB` en `app.py`
2. Agregar información en `config/advanced_config.py`
3. Crear assets necesarios (imágenes, modelos 3D)

## 📱 Compatibilidad

### Realidad Aumentada
- **Android**: 7.0+ con Chrome 81+
- **iOS**: 11.0+ con Safari 13+
- **Desktop**: Chrome 81+, Firefox 79+

### Realidad Virtual
- **Dispositivos VR**: Oculus Quest, HTC Vive, Samsung Gear VR
- **Cardboard**: Compatible con viewers básicos
- **WebXR**: Navegadores compatibles

## 🎨 Personalización

### Colores de Especialidades
Editar en `app.py`:
```python
'color': '#FF6B35'  # Color hex personalizado
```

### Modelos 3D
- Formato: GLTF 2.0 (.glb)
- Ubicación: `static/models/`
- Tamaño recomendado: < 10MB

### Imágenes 360°
- Formato: JPG/PNG
- Resolución: 4096x2048 (recomendado)
- Ubicación: `static/images/`

## 🚨 Solución de Problemas

### Error: "Módulo requests no encontrado"
```bash
pip install requests
```

### Error: "AR no soportado"
- Verificar permisos de cámara
- Usar HTTPS en producción
- Actualizar navegador

### Error: "VR no disponible"
- Verificar soporte WebXR
- Conectar dispositivo VR
- Usar navegador compatible

### Servidor no inicia
```bash
# Verificar puerto
netstat -an | grep :5000

# Cambiar puerto
python app.py --port 8080
```

## 📈 Estadísticas del Sistema

- **📊 Total de especialidades**: 9
- **🏢 Edificios del plantel**: 9
- **👥 Estudiantes**: 1,250
- **👨‍🏫 Docentes**: 85
- **🔬 Laboratorios**: 15
- **🛠️ Talleres**: 12

## 🤝 Contribuir

1. Fork el repositorio
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para detalles.

## 👥 Equipo de Desarrollo

- **Desarrollo Principal**: Equipo CETIS 1
- **Diseño UX/UI**: Departamento de Programación
- **Contenido Educativo**: Coordinaciones de Especialidad
- **Pruebas**: Estudiantes y Docentes

## 📞 Soporte

- **Email**: contacto@cetis1.edu.mx
- **Teléfono**: 55-1234-5678
- **Dirección**: Av. Universidad, Col. Del Valle, México, CDMX

---

**🎓 CETIS 1 - Formando el futuro tecnológico de México**

*Versión 2.0.0 - Octubre 2025*