class ARManager {
    constructor() {
        this.isARSupported = false;
        this.arSession = null;
        this.isARActive = false;
        this.markers = [];
        this.trackingData = new Map();
        this.especialidades = null;
        
        this.init();
    }

    async init() {
        await this.checkARSupport();
        await this.loadEspecialidades();
        this.setupUI();
    }

    async checkARSupport() {
        try {
            if ('xr' in navigator) {
                this.isARSupported = await navigator.xr.isSessionSupported('immersive-ar');
            } else {
                // Fallback para dispositivos que no soportan WebXR
                this.isARSupported = 'mediaDevices' in navigator && 'getUserMedia' in navigator.mediaDevices;
            }
        } catch (error) {
            console.warn('Error verificando soporte AR:', error);
            this.isARSupported = false;
        }
    }

    async loadEspecialidades() {
        try {
            const response = await fetch('/api/especialidades');
            this.especialidades = await response.json();
        } catch (error) {
            console.error('Error cargando especialidades:', error);
        }
    }

    setupUI() {
        // Crear interfaz de usuario para AR
        this.createARInterface();
    }

    createARInterface() {
        const arInterface = document.createElement('div');
        arInterface.id = 'ar-interface';
        arInterface.innerHTML = `
            <div class="ar-controls">
                <button id="start-ar-btn" class="ar-btn primary">
                    <i class="fas fa-camera"></i> Iniciar AR
                </button>
                <button id="stop-ar-btn" class="ar-btn secondary" style="display: none;">
                    <i class="fas fa-stop"></i> Detener AR
                </button>
                <button id="demo-detection-btn" class="ar-btn demo" style="display: none;">
                    <i class="fas fa-magic"></i> Demo
                </button>
                <div class="ar-info">
                    <p>Apunta tu cámara hacia los códigos QR en el plantel</p>
                    <small>Tip: Usa el botón "Demo" para ver una detección simulada</small>
                </div>
            </div>
            <div class="ar-viewer" id="ar-viewer" style="display: none;">
                <video id="ar-video" autoplay muted playsinline></video>
                <canvas id="ar-canvas"></canvas>
                <div class="ar-overlay">
                    <div class="ar-target-indicator">
                        <div class="crosshair"></div>
                        <p>Busca códigos QR o marcadores</p>
                    </div>
                </div>
            </div>
            <div class="ar-detection-info" id="ar-detection" style="display: none;">
                <h3>Área Detectada</h3>
                <div id="detection-content"></div>
            </div>
        `;

        // Agregar estilos
        const styles = document.createElement('style');
        styles.textContent = `
            #ar-interface {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: rgba(0,0,0,0.9);
                z-index: 10000;
                display: none;
                flex-direction: column;
            }

            .ar-controls {
                position: absolute;
                top: 20px;
                left: 20px;
                right: 20px;
                z-index: 10001;
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: rgba(0,0,0,0.8);
                padding: 15px;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            }

            .ar-btn {
                padding: 12px 20px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
                font-weight: bold;
                transition: all 0.3s ease;
                display: flex;
                align-items: center;
                gap: 8px;
            }

            .ar-btn.primary {
                background: #4CAF50;
                color: white;
            }

            .ar-btn.secondary {
                background: #f44336;
                color: white;
            }

            .ar-btn.demo {
                background: #ff9800;
                color: white;
            }

            .ar-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(0,0,0,0.3);
            }

            .ar-info {
                color: white;
                font-size: 14px;
            }

            .ar-viewer {
                position: relative;
                width: 100%;
                height: 100%;
                overflow: hidden;
            }

            #ar-video {
                width: 100%;
                height: 100%;
                object-fit: cover;
            }

            #ar-canvas {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                pointer-events: none;
            }

            .ar-overlay {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                text-align: center;
                color: white;
                font-size: 18px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
            }

            .crosshair {
                width: 60px;
                height: 60px;
                border: 3px solid #4CAF50;
                border-radius: 50%;
                margin: 0 auto 20px;
                position: relative;
                animation: pulse 2s infinite;
            }

            .crosshair::before,
            .crosshair::after {
                content: '';
                position: absolute;
                background: #4CAF50;
            }

            .crosshair::before {
                width: 20px;
                height: 3px;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
            }

            .crosshair::after {
                width: 3px;
                height: 20px;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
            }

            @keyframes pulse {
                0% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.1); opacity: 0.7; }
                100% { transform: scale(1); opacity: 1; }
            }

            .ar-detection-info {
                position: absolute;
                bottom: 20px;
                left: 20px;
                right: 20px;
                background: rgba(76, 175, 80, 0.95);
                color: white;
                padding: 20px;
                border-radius: 10px;
                backdrop-filter: blur(10px);
                transform: translateY(100%);
                transition: transform 0.3s ease;
            }

            .ar-detection-info.show {
                transform: translateY(0);
            }

            @media (max-width: 768px) {
                .ar-controls {
                    flex-direction: column;
                    gap: 10px;
                }
                
                .ar-btn {
                    width: 100%;
                    justify-content: center;
                }
            }
        `;

        document.head.appendChild(styles);
        document.body.appendChild(arInterface);

        // Configurar event listeners
        this.setupEventListeners();
    }

    setupEventListeners() {
        document.getElementById('start-ar-btn').addEventListener('click', () => {
            this.startAR();
        });

        document.getElementById('stop-ar-btn').addEventListener('click', () => {
            this.stopAR();
        });

        document.getElementById('demo-detection-btn').addEventListener('click', () => {
            this.triggerDemoDetection();
        });

        // Cerrar AR con tecla Escape
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && this.isARActive) {
                this.stopAR();
            }
        });
    }

    triggerDemoDetection() {
        if (!this.isARActive) return;
        
        // Forzar una detección inmediata para demostración
        const especialidades = Object.keys(this.especialidades || {});
        if (especialidades.length > 0) {
            const randomEsp = especialidades[Math.floor(Math.random() * especialidades.length)];
            this.onDetection(randomEsp);
            this.showDetectionFeedback();
            
            // Mostrar mensaje de demo
            this.showMessage('¡Detección simulada activada!', 'success');
        }
    }

    async startAR() {
        if (!this.isARSupported) {
            this.showMessage('Tu dispositivo no soporta Realidad Aumentada', 'error');
            return;
        }

        try {
            // Mostrar interfaz AR
            document.getElementById('ar-interface').style.display = 'flex';
            
            // Solicitar acceso a la cámara
            const stream = await navigator.mediaDevices.getUserMedia({ 
                video: { 
                    facingMode: 'environment',
                    width: { ideal: 1280 },
                    height: { ideal: 720 }
                } 
            });
            
            const video = document.getElementById('ar-video');
            const canvas = document.getElementById('ar-canvas');
            const ctx = canvas.getContext('2d');
            
            video.srcObject = stream;
            
            video.addEventListener('loadedmetadata', () => {
                canvas.width = video.videoWidth;
                canvas.height = video.videoHeight;
                
                // Iniciar detección
                this.startDetection(video, canvas, ctx);
            });

            // Actualizar controles
            document.getElementById('start-ar-btn').style.display = 'none';
            document.getElementById('stop-ar-btn').style.display = 'block';
            document.getElementById('demo-detection-btn').style.display = 'block';
            document.getElementById('ar-viewer').style.display = 'block';

            this.isARActive = true;
            this.showMessage('AR iniciado. Busca códigos QR en el plantel.', 'success');

        } catch (error) {
            console.error('Error iniciando AR:', error);
            this.showMessage('Error: No se pudo acceder a la cámara', 'error');
        }
    }

    stopAR() {
        // Detener stream de video
        const video = document.getElementById('ar-video');
        if (video.srcObject) {
            video.srcObject.getTracks().forEach(track => track.stop());
        }

        // Ocultar interfaz
        document.getElementById('ar-interface').style.display = 'none';
        document.getElementById('ar-detection').classList.remove('show');

        // Resetear controles
        document.getElementById('start-ar-btn').style.display = 'block';
        document.getElementById('stop-ar-btn').style.display = 'none';
        document.getElementById('demo-detection-btn').style.display = 'none';
        document.getElementById('ar-viewer').style.display = 'none';

        this.isARActive = false;
        this.trackingData.clear();
    }

    async startDetection(video, canvas, ctx) {
        if (!this.isARActive) return;

        // Aquí implementarías la detección de QR codes usando una librería como jsQR
        // Por ahora, simulamos la detección
        
        setTimeout(() => {
            if (this.isARActive) {
                this.simulateDetection();
                this.startDetection(video, canvas, ctx);
            }
        }, 1000);
    }

    simulateDetection() {
        // Simulación mejorada de detección para demostración
        
        // Si hay un objetivo solicitado, tratar de detectarlo con mayor probabilidad
        if (this.requestTarget) {
            // Incrementar probabilidad para el objetivo específico
            if (Math.random() < 0.4) { // 40% de probabilidad simulada por segundo
                if (this.requestTarget.tipo === 'especialidad' && this.especialidades[this.requestTarget.id]) {
                    this.onDetection(this.requestTarget.id);
                    return;
                }
                if (this.requestTarget.tipo === 'area' && this.requestTarget.especialidad && this.especialidades[this.requestTarget.especialidad]) {
                    const esp = this.especialidades[this.requestTarget.especialidad];
                    if (esp.areas && esp.areas[this.requestTarget.id]) {
                        this.onDetection(this.requestTarget.especialidad, this.requestTarget.id);
                        return;
                    }
                }
            }
        }

        // Detección aleatoria general - incrementada para mejor demostración
        if (Math.random() < 0.15) { // 15% de probabilidad cada segundo (mejor experiencia)
            const especialidades = Object.keys(this.especialidades || {});
            if (especialidades.length > 0) {
                const randomEsp = especialidades[Math.floor(Math.random() * especialidades.length)];
                this.onDetection(randomEsp);
                
                // Mostrar mensaje de confirmación de detección
                this.showDetectionFeedback();
            }
        }
    }

    showDetectionFeedback() {
        // Feedback visual temporal para indicar que se detectó algo
        const overlay = document.querySelector('.ar-overlay');
        if (overlay) {
            const originalHTML = overlay.innerHTML;
            overlay.innerHTML = `
                <div class="detection-flash" style="color: #4CAF50; font-size: 24px; font-weight: bold;">
                    <i class="fas fa-check-circle" style="font-size: 2em; margin-bottom: 10px;"></i><br>
                    ¡Código detectado!
                </div>
            `;
            
            setTimeout(() => {
                overlay.innerHTML = originalHTML;
            }, 2000);
        }
    }

    onDetection(especialidadId, overrideAreaId = null) {
        if (!this.especialidades || !this.especialidades[especialidadId]) return;

        const especialidad = this.especialidades[especialidadId];
        let area = null;

        if (overrideAreaId && especialidad.areas && especialidad.areas[overrideAreaId]) {
            area = especialidad.areas[overrideAreaId];
        } else if (this.requestTarget && this.requestTarget.tipo === 'area' && this.requestTarget.especialidad === especialidadId && this.requestTarget.id && especialidad.areas[this.requestTarget.id]) {
            area = especialidad.areas[this.requestTarget.id];
        } else {
            const areas = Object.values(especialidad.areas);
            area = areas[Math.floor(Math.random() * areas.length)];
        }

        this.showDetectionInfo(especialidad, area);
    }

    showDetectionInfo(especialidad, area) {
        const detectionDiv = document.getElementById('ar-detection');
        const contentDiv = document.getElementById('detection-content');
        
        contentDiv.innerHTML = `
            <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 15px;">
                <i class="${especialidad.icono}" style="font-size: 2em; color: ${especialidad.color};"></i>
                <div>
                    <h4 style="margin: 0; color: white;">${especialidad.nombre}</h4>
                    <p style="margin: 5px 0; opacity: 0.9;">${area.nombre}</p>
                </div>
            </div>
            <p style="margin: 10px 0; font-size: 14px;">${especialidad.descripcion}</p>
            <div style="margin-top: 15px;">
                <strong>📍 Ubicación:</strong> ${area.edificio} - ${area.salon || 'N/A'}<br>
                <strong>👥 Capacidad:</strong> ${area.capacidad || 'N/A'} estudiantes
            </div>
            <div style="margin-top: 15px; display: flex; gap: 10px;">
                <button onclick="arManager.openVRTour('${especialidad.id}')" class="ar-btn primary" style="padding: 8px 16px;">
                    <i class="fas fa-vr-cardboard"></i> Tour VR
                </button>
                <button onclick="arManager.showMoreInfo('${especialidad.id}')" class="ar-btn secondary" style="padding: 8px 16px;">
                    <i class="fas fa-info-circle"></i> Más Info
                </button>
            </div>
        `;

        detectionDiv.style.display = 'block';
        detectionDiv.classList.add('show');

        // Auto-ocultar después de 10 segundos
        setTimeout(() => {
            detectionDiv.classList.remove('show');
        }, 10000);
    }

    openVRTour(especialidadId) {
        // Detener AR y abrir tour VR
        this.stopAR();
        window.open(`/vr/tour-completo?especialidad=${especialidadId}`, '_blank');
    }

    showMoreInfo(especialidadId) {
        if (!this.especialidades || !this.especialidades[especialidadId]) return;
        
        const especialidad = this.especialidades[especialidadId];
        const areas = Object.values(especialidad.areas);
        
        let areasList = areas.map(area => `
            <li style="margin: 5px 0;">
                <strong>${area.nombre}</strong><br>
                <small>${area.edificio} - ${area.salon || 'N/A'}</small>
            </li>
        `).join('');

        const modal = document.createElement('div');
        modal.innerHTML = `
            <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); z-index: 20000; display: flex; justify-content: center; align-items: center;" onclick="this.remove()">
                <div style="background: white; padding: 30px; border-radius: 15px; max-width: 500px; width: 90%; max-height: 80%; overflow-y: auto;" onclick="event.stopPropagation()">
                    <div style="margin-bottom: 15px;">
                        <button onclick="this.closest('div').remove()" style="background: #6c757d; color: white; border: none; padding: 8px 15px; border-radius: 6px; cursor: pointer; font-size: 14px;">
                            <i class="fas fa-arrow-left"></i> Regresar al AR
                        </button>
                    </div>
                    <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 20px;">
                        <i class="${especialidad.icono}" style="font-size: 3em; color: ${especialidad.color};"></i>
                        <div>
                            <h2 style="margin: 0; color: #333;">${especialidad.nombre}</h2>
                            <p style="margin: 5px 0; color: #666;">${especialidad.descripcion}</p>
                        </div>
                    </div>
                    <h3 style="color: #333;">Espacios disponibles:</h3>
                    <ul style="list-style: none; padding: 0;">
                        ${areasList}
                    </ul>
                    <div style="margin-top: 20px; text-align: center;">
                        <button onclick="this.closest('div').remove()" style="padding: 10px 20px; background: #8A1538; color: white; border: none; border-radius: 8px; cursor: pointer;">
                            <i class="fas fa-times"></i> Cerrar
                        </button>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }

    showMessage(message, type = 'info') {
        const toast = document.createElement('div');
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 8px;
            color: white;
            font-weight: bold;
            z-index: 30000;
            animation: slideIn 0.3s ease;
            ${type === 'error' ? 'background: #f44336;' : 'background: #4CAF50;'}
        `;
        toast.textContent = message;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
        `;
        document.head.appendChild(style);

        document.body.appendChild(toast);

        setTimeout(() => {
            toast.remove();
            style.remove();
        }, 4000);
    }

    // Método público para iniciar desde otros componentes
    // Puede recibir un objeto options: { tipo: 'especialidad'|'area', id: '<id>', especialidad: '<espId>' }
    launch(options) {
        this.requestTarget = options || null;
        this.startAR();
    }
}

// Instancia global
const arManager = new ARManager();