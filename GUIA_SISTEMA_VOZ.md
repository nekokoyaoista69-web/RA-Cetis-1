# 🔊 SISTEMA DE VOZ (TTS) - CETIS 1

## 📋 Funcionalidades Implementadas

### ✨ **Características Principales**
- **🎤 Síntesis de voz nativa** usando Web Speech API
- **🌐 Soporte multiidioma** con prioridad para español
- **⏸️ Control completo** de reproducción (play/pause/stop)
- **🎨 Feedback visual** con animaciones y cambios de iconos
- **♿ Accesibilidad mejorada** para usuarios con discapacidades visuales

---

## 🚀 **Cómo Usar el Sistema de Voz**

### 1️⃣ **En la Sección "Especialidades"**
- Haz clic en **"Ver Especialidades"** desde el menú principal
- **🔊 Botón "Escuchar Resumen"**: Narra información general de todas las especialidades
- **🎯 Botones individuales**: Cada especialidad tiene su propio botón de voz (ícono de altavoz)

### 2️⃣ **Controles Disponibles**
- **▶️ Reproducir**: Clic en cualquier botón de voz 🔊
- **⏸️ Detener**: Clic nuevamente para pausar la lectura
- **🔄 Cambiar**: Puedes cambiar entre diferentes narraciones

---

## 🛠️ **Funcionalidades Técnicas**

### **📱 Compatibilidad**
- ✅ **Chrome/Edge**: Soporte completo
- ✅ **Firefox**: Soporte completo
- ✅ **Safari**: Soporte básico
- ⚠️ **Móviles**: Varía según dispositivo

### **🎛️ Configuraciones**
```javascript
// Parámetros de voz ajustables
{
    rate: 0.9,      // Velocidad (0.1 - 10)
    pitch: 1,       // Tono (0 - 2)  
    volume: 1       // Volumen (0 - 1)
}
```

### **🎨 Estados Visuales**
- **🔊 Inactivo**: Ícono de altavoz azul
- **🔴 Activo**: Ícono de stop con animación pulsante
- **✨ Hover**: Efecto de elevación y sombra

---

## 📍 **Ubicaciones de Botones de Voz**

### **🏠 Modal Principal de Especialidades**
```
┌─────────────────────────────────────┐
│ [← Regresar]     [🔊 Escuchar Resumen] │
│                                     │
│ 🎓 Especialidades Técnicas           │
│ ┌─────────────────────────────────┐   │
│ │ 9 Especialidades | 3 años | ... │   │
│ └─────────────────────────────────┘   │
└─────────────────────────────────────┘
```

### **🎯 Tarjetas Individuales de Especialidades**
```
┌─────────────────────────────────────┐
│ [🔧] Programación              [🔊] │
│      Desarrollo de software        │
│      Equipamiento: IDE, Servidores │
│      Campo: Tecnología, Apps      │
└─────────────────────────────────────┘
```

---

## 📝 **Contenido de las Narraciones**

### **🎤 Resumen General** (Botón principal)
> "Especialidades Técnicas del CETIS 1. El Centro de Estudios Tecnológicos Industrial y de Servicios número 1, ofrece 9 especialidades técnicas diferentes. Cada programa tiene una duración de 3 años, equivalente a 6 semestres..."

### **🎯 Especialidades Individuales**
> "Programación. Desarrollo de aplicaciones y sistemas informáticos. Cuenta con 4 espacios de trabajo. Equipamiento principal: IDEs, Servidores, Bases de datos. Campo laboral: Industria, servicios y emprendimiento. Duración: 3 años, 6 semestres."

---

## 🎨 **Animaciones y Efectos**

### **✨ Efectos Visuales**
- **Hover**: Los botones se elevan con sombra
- **Active**: Animación pulsante durante la lectura
- **Transition**: Cambios suaves de iconos y colores

### **🎯 Indicadores de Estado**
- **🔊 Disponible**: Ícono azul estático
- **🔴 Reproduciendo**: Ícono rojo con pulso
- **⏸️ Detenido**: Regresa al estado inicial

---

## ♿ **Accesibilidad**

### **🎯 Características Inclusivas**
- **Tooltips descriptivos**: "Escuchar información", "Detener lectura"
- **Contraste alto**: Botones visibles en todos los fondos
- **Keyboard navigation**: Botones accesibles por teclado
- **Screen reader friendly**: Compatibilidad con lectores de pantalla

### **🌐 Soporte Multiidioma**
- **Español (prioridad)**: Voces nativas en español mexicano
- **Fallback**: Sistema automático a otros idiomas disponibles
- **Configuración dinámica**: Detección automática de voces del sistema

---

## 🚀 **Casos de Uso**

### **👨‍🎓 Para Estudiantes**
- Escuchar información mientras realizan otras tareas
- Mejor comprensión para estudiantes auditivos
- Accesibilidad para estudiantes con dislexia

### **👨‍🏫 Para Orientadores**
- Presentaciones más dinámicas
- Herramienta de apoyo en ferias educativas
- Experiencia multimedia completa

### **👥 Para Familias**
- Información accesible para todos los miembros
- Experiencia compartida e interactiva
- Mejor comprensión para diferentes edades

---

## 🔧 **Instrucciones de Uso Rápido**

1. **Navegar** al menú principal
2. **Seleccionar** "Especialidades"
3. **Probar** "Escuchar Resumen" para información general
4. **Explorar** botones individuales en cada especialidad
5. **Controlar** la reproducción con los mismos botones
6. **Disfrutar** de la experiencia multimedia completa

---

## 🎉 **¡Resultado Final!**

El sistema de voz transforma la aplicación CETIS 1 en una experiencia multimedia completa, mejorando significativamente la accesibilidad y usabilidad para todos los usuarios. La implementación es robusta, visualmente atractiva y técnicamente sólida.

**✨ ¡Explora las especialidades de una manera completamente nueva!**