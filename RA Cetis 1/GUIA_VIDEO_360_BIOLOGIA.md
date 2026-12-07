# 🔬 GUÍA DE ACCESO - VIDEO 360° LABORATORIO DE BIOLOGÍA

## 🎯 **Cómo Acceder al Tour Virtual 360°**

### 📍 **Ruta de Navegación Completa**
```
🏠 Menú Principal 
    ↓
🥽 Explorar en VR (botón "Ver Especialidades VR")
    ↓  
🔬 Laboratorista Químico Biólogo (card verde con microscopio)
    ↓
🧪 Laboratorio de Biología (botón "Explorar VR")
    ↓
🎥 Modal con Video 360° - Tour Virtual Inmersivo
```

---

## 🚀 **Instrucciones Paso a Paso**

### **1️⃣ Desde el Menú Principal**
- Localiza el card **"Explorar en VR"** (ícono de gafas VR moradas)
- Haz clic en **"Ver Especialidades VR"**

### **2️⃣ En la Lista de Especialidades VR**
- Busca el card **"Laboratorista Químico Biólogo"**
- Identificado por:
  - 🔬 **Icono**: Microscopio
  - 🟢 **Color**: Verde (#27AE60)
  - 📝 **Descripción**: "Especialidad en análisis químicos, microbiología..."
- Haz clic en todo el card

### **3️⃣ En la Página de Biología**
- Verás el área: **"Laboratorio de Biología"**
- Ubicación: **Edificio J - J-101**
- Capacidad: **28 estudiantes**
- Haz clic en **"Explorar VR"** (botón verde)

### **4️⃣ Disfruta el Tour 360°**
- Se abrirá un modal grande con el video embebido
- **URL del video**: https://teliportme.com/view/2487638
- **Tamaño**: Ancho completo, altura 600px
- **Funciones**: Navegación 360°, zoom, pantalla completa

---

## 🎮 **Características del Tour Virtual**

### **📺 Especificaciones del Video**
- **🌐 Plataforma**: Teliport.me (especializada en tours 360°)
- **📐 Dimensiones**: 100% ancho x 600px alto
- **🎯 Tipo**: Tour virtual interactivo 360°
- **📱 Compatibilidad**: Desktop y móvil

### **🛠️ Controles Disponibles**
- **🖱️ Mouse**: Arrastra para mirar alrededor
- **🔍 Zoom**: Rueda del mouse para acercar/alejar
- **📱 Táctil**: Toca y arrastra en dispositivos móviles
- **🖥️ Pantalla completa**: Botón disponible en el iframe

### **🎨 Interfaz del Modal**
```
┌─────────────────────────────────────────────┐
│ [← Regresar] 🔬 Laboratorio de Biología     │
│                                             │
│ 📍 Edificio J - J-101 | 👥 28 estudiantes   │
│ 🎮 Tour Virtual 360°                        │
│                                             │
│ ┌─────────────────────────────────────────┐ │
│ │                                         │ │
│ │         VIDEO 360° IFRAME               │ │
│ │       (600px de altura)                 │ │
│ │                                         │ │
│ └─────────────────────────────────────────┘ │
│                                             │
│ 🧪 Equipamiento:                            │
│ [Microscopios] [Centrífugas] [Autoclave]    │
│ [Incubadoras] [Reactivos químicos]          │
│                                             │
│ 💡 Consejos de navegación                   │
│ • Arrastra con el mouse para mirar          │
│ • Usa la rueda para zoom                    │
│                                             │
│           [✅ Finalizar Tour]                │
└─────────────────────────────────────────────┘
```

---

## 🔧 **Especificaciones Técnicas**

### **🗄️ Backend (app.py)**
```python
'biologia': {
    'id': 'biologia',
    'nombre': 'Laboratorista Químico Biólogo',
    'color': '#27AE60',
    'icono': 'fas fa-microscope',
    'areas': {
        'laboratorio_biologia': {
            'video_360': 'https://teliportme.com/view/2487638',
            'descripcion_360': 'Tour virtual 360° del laboratorio...'
        }
    }
}
```

### **🖥️ Frontend (index.html)**
```javascript
// Detección automática de laboratorio de biología
if (especialidadId === 'biologia' && areaId === 'laboratorio_biologia') {
    await this.showBiologyVR360();
} else {
    window.open(`/vr/${especialidadId}/${areaId}`, '_blank');
}
```

### **📺 Iframe Embebido**
```html
<iframe 
    src="${areaData.video_360}" 
    width="100%" 
    height="600px" 
    frameborder="0" 
    allowfullscreen>
</iframe>
```

---

## 📱 **Compatibilidad y Soporte**

### **✅ Navegadores Compatibles**
- **🌐 Chrome/Chromium**: Soporte completo
- **🔷 Microsoft Edge**: Soporte completo
- **🦊 Firefox**: Funcional
- **🍎 Safari**: Básico

### **📱 Dispositivos Soportados**
- **💻 Desktop**: Experiencia completa
- **📱 Tablets**: Navegación táctil
- **📲 Móviles**: Versión adaptada

### **🌐 Requisitos de Red**
- **📡 Conexión estable**: Para carga del video
- **⚡ Velocidad mínima**: 5 Mbps recomendado
- **🚀 Carga optimizada**: Video streaming desde Teliport.me

---

## 💡 **Consejos de Uso**

### **🎯 Para Estudiantes Prospecto**
1. **Explora completamente**: Mira en todas las direcciones
2. **Identifica equipamiento**: Busca microscopios, centrífugas, etc.
3. **Imagina las prácticas**: Visualiza las actividades del laboratorio
4. **Compara con otras especialidades**: Ve otros laboratorios VR

### **👨‍🏫 Para Orientadores**
1. **Demostración dirigida**: Señala elementos específicos
2. **Explicación contextual**: Relate el equipamiento con las materias
3. **Comparación práctica**: Muestra ventajas del laboratorio
4. **Interacción guiada**: Permite que el estudiante explore

### **🎪 Para Ferias Educativas**
1. **Atractivo visual**: El video 360° impresiona
2. **Experiencia inmersiva**: Sensación de estar realmente ahí
3. **Tecnología moderna**: Demuestra innovación del plantel
4. **Información detallada**: Combina visual con datos técnicos

---

## 🎊 **Características Destacadas**

### **🆕 Implementación Técnica**
- ✅ **Detección automática** del laboratorio de biología
- ✅ **Modal personalizado** de tamaño grande (95% ancho, 1200px máx)
- ✅ **Iframe responsivo** con altura fija de 600px
- ✅ **URL externa** desde Teliport.me
- ✅ **Integración fluida** con el sistema VR existente

### **🎨 Experiencia de Usuario**
- ✅ **Navegación intuitiva** desde el menú principal
- ✅ **Información contextual** del laboratorio
- ✅ **Controles claros** con instrucciones de uso
- ✅ **Diseño atractivo** con iconos y colores temáticos
- ✅ **Accesibilidad completa** con botones de regreso

---

## 🎉 **¡Disfruta el Tour Virtual!**

El **Laboratorio de Biología** ahora cuenta con una experiencia completamente inmersiva que permite a los estudiantes:

- 🔬 **Explorar el espacio** como si estuvieran físicamente ahí
- 🧪 **Identificar equipamiento** especializado in situ
- 📚 **Comprender la especialidad** de manera visual
- 🎯 **Tomar decisiones informadas** sobre su futuro académico

**✨ Una ventana virtual al mundo de la microbiología y análisis clínico ✨**

---

**🎯 URL Directa**: Menu → Explorar en VR → Laboratorista Químico Biólogo → Laboratorio de Biología → ¡Tour 360°!