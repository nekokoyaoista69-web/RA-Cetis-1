from flask import Flask, render_template, jsonify, request, send_from_directory, send_file

import os
import json
from datetime import datetime
import uuid
from network_utils import get_lan_ip

app = Flask(__name__)

# Configuración
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max-limit
app.config['SECRET_KEY'] = 'cetis1-ra-vr-app-2025'

# Base de datos simulada ampliada con todas las especialidades y ubicaciones del CETIS
ESPECIALIDADES_DB = {
        'electricidad': {
        'id': 'electricidad',
        'nombre': 'Electricidad',
        'descripcion': 'Especialidad técnica en sistemas eléctricos, instalaciones residenciales e industriales',
        'color': '#FF6B35',
        'icono': 'fas fa-bolt',
        'areas': {
            'taller_electricidad': {
                'nombre': 'Taller de Electricidad',
                'ubicacion': {'lat': 19.2465, 'lng': -99.0140},
                'edificio': 'Edificio A',
                'piso': 1,
                'salon': 'A-101',
                'capacidad': 25,
                'equipamiento': ['Multímetros', 'Fuentes de poder', 'Protoboards', 'Herramientas eléctricas'],
                'modelo_3d': 'models/taller_electricidad.glb',
                'imagen_360': 'images/electricidad_360.jpg',
                'video_360': 'https://teliportme.com/view/2648367?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/2648367?utm_medium=android&utm_source=share-panorama',
                    'https://teliportme.com/view/2648373?utm_medium=android&utm_source=share-panorama'
                ],
                'descripcion_360': 'Tour virtual 360° del Taller de Electricidad'
            },
            'laboratorio_instalaciones': {
                'nombre': 'Laboratorio de Instalaciones',
                'ubicacion': {'lat': 19.2466, 'lng': -99.0141},
                'edificio': 'Edificio A',
                'piso': 2,
                'salon': 'A-201',
                'capacidad': 20,
                'equipamiento': ['Tableros eléctricos', 'Canaletas', 'Tubería conduit', 'Medidores de energía']
            }
        }
    },
    'programacion': {
        'id': 'programacion',
        'nombre': 'Programación',
        'descripcion': 'Desarrollo de software, aplicaciones web y móviles, bases de datos',
        'color': '#4ECDC4',
        'icono': 'fas fa-code',
        'areas': {
            'laboratorio_computo_1': {
                'nombre': 'Laboratorio de Cómputo 1',
                'ubicacion': {'lat': 19.2467, 'lng': -99.0142},
                'edificio': 'Edificio B',
                'piso': 1,
                'salon': 'B-101',
                'capacidad': 30,
                'equipamiento': ['Computadoras HP', 'Servidores', 'Proyectores interactivos', 'Pizarras digitales'],
                'video_360': 'https://teliportme.com/view/2488011',
                'descripcion_360': 'Tour virtual 360° del laboratorio de programación con estaciones de trabajo modernas'
            },
            'laboratorio_computo_2': {
                'nombre': 'Laboratorio de Cómputo 2',
                'ubicacion': {'lat': 19.2468, 'lng': -99.0143},
                'edificio': 'Edificio B',
                'piso': 2,
                'salon': 'B-201',
                'capacidad': 28,
                'equipamiento': ['Computadoras Dell', 'Cámaras web', 'Microfonos', 'Software especializado']
            },
            'sala_servidores': {
                'nombre': 'Sala de Servidores',
                'ubicacion': {'lat': 19.2469, 'lng': -99.0144},
                'edificio': 'Edificio B',
                'piso': 3,
                'salon': 'B-301',
                'capacidad': 8,
                'equipamiento': ['Rack de servidores', 'UPS', 'Switches managed', 'Sistema de monitoreo']
            }
        }
    },
    'mecatronica': {
        'id': 'mecatronica',
        'nombre': 'Mecatrónica',
        'descripcion': 'Integración de sistemas mecánicos, electrónicos y de control automatizado',
        'color': "#D14582",
        'icono': 'fas fa-cogs',
        'areas': {
            'laboratorio_mecatronica': {
                'nombre': 'Laboratorio de Mecatrónica',
                'ubicacion': {'lat': 19.2470, 'lng': -99.0145},
                'edificio': 'Edificio C',
                'piso': 1,
                'salon': 'C-101',
                'capacidad': 20,
                'equipamiento': ['Brazos robóticos', 'PLCs', 'Sensores industriales', 'Actuadores neumáticos']
            },
            'taller_automatizacion': {
                'nombre': 'Taller de Automatización',
                'ubicacion': {'lat': 19.2471, 'lng': -99.0146},
                'edificio': 'Edificio C',
                'piso': 2,
                'salon': 'C-201',
                'capacidad': 18,
                'equipamiento': ['Bandas transportadoras', 'Sistemas de control', 'HMI', 'Variadores de frecuencia']
            }
        }
    },
    'automotriz': {
        'id': 'automotriz',
        'nombre': 'Mantenimiento Automotriz',
        'descripcion': 'Diagnóstico, reparación y mantenimiento de vehículos automotores',
        'color': '#F39C12',
        'icono': 'fas fa-car',
        'areas': {
            'taller_automotriz': {
                'nombre': 'Taller Automotriz',
                'ubicacion': {'lat': 19.2472, 'lng': -99.0147},
                'edificio': 'Edificio D',
                'piso': 1,
                'salon': 'D-101',
                'capacidad': 15,
                'equipamiento': ['Elevadores hidráulicos', 'Scanner automotriz', 'Herramientas especializadas', 'Compresores'],
                'video_360': 'https://teliportme.com/view/2648381?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/2648381?utm_medium=android&utm_source=share-panorama'
                ],
                'descripcion_360': 'Tour virtual 360° del Taller Automotriz'
            },
            'laboratorio_motores': {
                'nombre': 'Laboratorio de Motores',
                'ubicacion': {'lat': 19.2473, 'lng': -99.0148},
                'edificio': 'Edificio D',
                'piso': 2,
                'salon': 'D-201',
                'capacidad': 12,
                'equipamiento': ['Motores didácticos', 'Dinamómetros', 'Bancos de prueba', 'Osciloscopios automotrices']
            }
        }
    },
    'electromovilidad': {
        'id': 'electromovilidad',
        'nombre': 'Electromovilidad',
        'descripcion': 'Tecnologías de transporte eléctrico y sistemas de energía sustentable',
        'color': '#27AE60',
        'icono': 'fas fa-charging-station',
        'areas': {
            'laboratorio_baterias': {
                'nombre': 'Laboratorio de Baterías',
                'ubicacion': {'lat': 19.2474, 'lng': -99.0149},
                'edificio': 'Edificio E',
                'piso': 1,
                'salon': 'E-101',
                'capacidad': 16,
                'equipamiento': ['Celdas de ion-litio', 'Cargadores inteligentes', 'Analizadores de batería', 'Sistemas BMS'],
                'video_360': 'https://teliportme.com/view/2648384?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/2648384?utm_medium=android&utm_source=share-panorama'
                ],
                'descripcion_360': 'Tour virtual 360° del Laboratorio de Electromovilidad'
            },
            'taller_vehiculos_electricos': {
                'nombre': 'Taller de Vehículos Eléctricos',
                'ubicacion': {'lat': 19.2475, 'lng': -99.0150},
                'edificio': 'Edificio E',
                'piso': 2,
                'salon': 'E-201',
                'capacidad': 12,
                'equipamiento': ['Vehículos eléctricos didácticos', 'Estaciones de carga', 'Motores eléctricos', 'Inversores']
            }
        }
    },
    'inteligencia_artificial': {
        'id': 'ia',
        'nombre': 'Inteligencia Artificial',
        'descripcion': 'Desarrollo de sistemas inteligentes, machine learning y deep learning',
        'color': '#9B59B6',
        'icono': 'fas fa-brain',
        'areas': {
            'laboratorio_ia': {
                'nombre': 'Laboratorio de IA',
                'ubicacion': {'lat': 19.2476, 'lng': -99.0151},
                'edificio': 'Edificio F',
                'piso': 1,
                'salon': 'F-101',
                'capacidad': 24,
                'equipamiento': ['GPUs NVIDIA', 'Workstations AI', 'Cámaras de visión artificial', 'Sensores IoT'],
                'video_360': 'https://teliportme.com/view/2498941?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/2498941?utm_medium=android&utm_source=share-panorama',
                    'https://teliportme.com/view/2498944?utm_medium=android&utm_source=share-panorama',
                    'https://teliportme.com/view/2498946?utm_medium=android&utm_source=share-panorama'
                ],
                'nombres_videos_360': ['Laboratorio de IA', 'Lab.G', 'Lab.A'],
                'descripcion_360': 'Tour virtual 360° del Laboratorio de Inteligencia Artificial'
            },
            'centro_datos': {
                'nombre': 'Centro de Datos',
                'ubicacion': {'lat': 19.2477, 'lng': -99.0152},
                'edificio': 'Edificio F',
                'piso': 2,
                'salon': 'F-201',
                'capacidad': 6,
                'equipamiento': ['Servidores AI', 'Cluster de cómputo', 'Almacenamiento masivo', 'Refrigeración especializada']
            }
        }
    },
    'soporte_computo': {
        'id': 'soporte',
        'nombre': 'Soporte y Mantenimiento de Equipo de Cómputo',
        'descripcion': 'Diagnóstico, reparación y mantenimiento de equipos informáticos',
        'color': '#E74C3C',
        'icono': 'fas fa-laptop',
        'areas': {
            'taller_reparacion': {
                'nombre': 'Taller de Reparación',
                'ubicacion': {'lat': 19.2478, 'lng': -99.0153},
                'edificio': 'Edificio G',
                'piso': 1,
                'salon': 'G-101',
                'capacidad': 20,
                'equipamiento': ['Estaciones de soldadura', 'Multímetros digitales', 'Componentes electrónicos', 'Herramientas de precisión'],
                'video_360': 'https://teliportme.com/view/0?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/0?utm_medium=android&utm_source=share-panorama'
                ],
                'descripcion_360': 'Tour virtual 360° del Taller de Reparación de Equipo de Cómputo'
            },
            'laboratorio_hardware': {
                'nombre': 'Laboratorio de Hardware',
                'ubicacion': {'lat': 19.2479, 'lng': -99.0154},
                'edificio': 'Edificio G',
                'piso': 2,
                'salon': 'G-201',
                'capacidad': 18,
                'equipamiento': ['Computadoras desmontables', 'Tarjetas madre', 'Procesadores', 'Memorias RAM']
            }
        }
    },
    'robotica': {
        'id': 'robotica',
        'nombre': 'Robótica y Automatización',
        'descripcion': 'Diseño, programación y control de sistemas robóticos industriales',
        'color': '#34495E',
        'icono': 'fas fa-robot',
        'areas': {
            'laboratorio_robotica': {
                'nombre': 'Laboratorio de Robótica',
                'ubicacion': {'lat': 19.2480, 'lng': -99.0155},
                'edificio': 'Edificio H',
                'piso': 1,
                'salon': 'H-101',
                'capacidad': 16,
                'equipamiento': ['Robots industriales', 'Kits de robótica', 'Sensores avanzados', 'Controladores robóticos']
            }
        }
    },
    'comercio_internacional': {
        'id': 'comercio',
        'nombre': 'Comercio Internacional y Aduanas',
        'descripcion': 'Operaciones de comercio exterior, logística y procesos aduaneros',
        'color': '#16A085',
        'icono': 'fas fa-globe',
        'areas': {
            'aula_comercio': {
                'nombre': 'Aula de Comercio Internacional',
                'ubicacion': {'lat': 19.2481, 'lng': -99.0156},
                'edificio': 'Edificio I',
                'piso': 1,
                'salon': 'I-101',
                'capacidad': 35,
                'equipamiento': ['Simuladores aduanales', 'Software logístico', 'Proyectores', 'Sistema de videoconferencia'],
                'video_360': 'https://teliportme.com/view/2648382?utm_medium=android&utm_source=share-panorama',
                'videos_360': [
                    'https://teliportme.com/view/2648382?utm_medium=android&utm_source=share-panorama'
                ],
                'descripcion_360': 'Tour virtual 360° del Aula de Comercio Internacional y Aduanas'
            }
        }
    }
}

# Información general del plantel
PLANTEL_INFO = {
    'nombre': 'Centro de Estudios Tecnológicos Industrial y de Servicios No. 1 "Coronel Matilde Galicia Rioja"',
    'nombre_corto': 'CETIS 1',
    'direccion': 'Av. Estanislao Ramírez Ruiz 301, Amp. Selene, Tláhuac, 13430 Ciudad de México, CDMX',
    'ubicacion_centro': {'lat': 19.2464, 'lng': -99.0139},
    'telefono': '55-2647-4400',
    'email': 'cetis001@dgeti.sems.gob.mx',
    'sitio_web': 'https://cetis001.edu.mx',
    'subsistema': 'Dirección General de Educación Tecnológica Industrial (DGETI)',
    'cct': '09DCT0001Q',
    'horarios': {
        'matutino': '07:00 - 13:30',
        'vespertino': '14:00 - 20:30'
    },
    'total_estudiantes': 1250,
    'total_docentes': 85,
    'personal_administrativo': 25,
    'año_fundacion': 1971,
    'nivel_educativo': 'Educación Media Superior',
    'tipo_institucion': 'Preparatoria Técnica',
    'modalidad': 'Bachillerato Tecnológico',
    'duracion_estudios': '3 años (6 semestres)',
    'zona_escolar': 'Tláhuac, Ciudad de México'
}

# Rutas principales
@app.route('/')
def inicio():
    return render_template('index.html')

# API para obtener información del plantel
@app.route('/api/plantel')
def get_plantel_info():
    return jsonify(PLANTEL_INFO)

# API para obtener todas las especialidades
@app.route('/api/especialidades')
def get_especialidades():
    return jsonify(ESPECIALIDADES_DB)

@app.route('/api/especialidades/<especialidad_id>')
def get_especialidad(especialidad_id):
    if especialidad_id in ESPECIALIDADES_DB:
        return jsonify(ESPECIALIDADES_DB[especialidad_id])
    return jsonify({'error': 'Especialidad no encontrada'}), 404

# API para obtener información de áreas específicas
@app.route('/api/especialidades/<especialidad_id>/areas/<area_id>')
def get_area_especifica(especialidad_id, area_id):
    if especialidad_id in ESPECIALIDADES_DB:
        especialidad = ESPECIALIDADES_DB[especialidad_id]
        if area_id in especialidad['areas']:
            area_info = especialidad['areas'][area_id].copy()
            area_info['especialidad'] = {
                'id': especialidad_id,
                'nombre': especialidad['nombre'],
                'color': especialidad['color']
            }
            return jsonify(area_info)
        return jsonify({'error': 'Área no encontrada'}), 404
    return jsonify({'error': 'Especialidad no encontrada'}), 404

# API para búsqueda de espacios
@app.route('/api/buscar')
def buscar_espacios():
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify({'error': 'Parámetro de búsqueda requerido'}), 400
    
    resultados = []
    for esp_id, especialidad in ESPECIALIDADES_DB.items():
        # Buscar en nombre de especialidad
        if query in especialidad['nombre'].lower():
            resultados.append({
                'tipo': 'especialidad',
                'id': esp_id,
                'nombre': especialidad['nombre'],
                'descripcion': especialidad['descripcion'],
                'color': especialidad['color']
            })
        
        # Buscar en áreas
        for area_id, area in especialidad['areas'].items():
            if (query in area['nombre'].lower() or 
                any(query in equipo.lower() for equipo in area.get('equipamiento', []))):
                resultados.append({
                    'tipo': 'area',
                    'especialidad_id': esp_id,
                    'especialidad_nombre': especialidad['nombre'],
                    'id': area_id,
                    'nombre': area['nombre'],
                    'edificio': area.get('edificio', ''),
                    'salon': area.get('salon', ''),
                    'color': especialidad['color']
                })
    
    return jsonify({
        'query': query,
        'total_resultados': len(resultados),
        'resultados': resultados
    })

# API para obtener mapa general del campus
@app.route('/api/mapa/campus')
def get_mapa_campus():
    edificios = {}
    
    # Agrupar áreas por edificios
    for esp_id, especialidad in ESPECIALIDADES_DB.items():
        for area_id, area in especialidad['areas'].items():
            edificio = area.get('edificio', 'Sin asignar')
            if edificio not in edificios:
                edificios[edificio] = {
                    'nombre': edificio,
                    'especialidades': [],
                    'areas': [],
                    'coordenadas': []
                }
            
            if esp_id not in [e['id'] for e in edificios[edificio]['especialidades']]:
                edificios[edificio]['especialidades'].append({
                    'id': esp_id,
                    'nombre': especialidad['nombre'],
                    'color': especialidad['color']
                })
            
            edificios[edificio]['areas'].append({
                'id': area_id,
                'especialidad_id': esp_id,
                'nombre': area['nombre'],
                'piso': area.get('piso', 1),
                'salon': area.get('salon', ''),
                'capacidad': area.get('capacidad', 0),
                'ubicacion': area['ubicacion']
            })
            
            edificios[edificio]['coordenadas'].append(area['ubicacion'])
    
    return jsonify({
        'plantel': PLANTEL_INFO,
        'edificios': edificios,
        'total_edificios': len(edificios),
        'total_especialidades': len(ESPECIALIDADES_DB)
    })

# Rutas para AR
@app.route('/api/ar/markers')
def get_ar_markers():
    """Obtiene los marcadores AR para el escaneo"""
    markers = {
        'markers': [
            {
                'id': 'marker1',
                'pattern': 'patterns/pattern-cetis.patt',
                'modelo_3d': 'models/edificio.glb'
            }
        ]
    }
    return jsonify(markers)

# Rutas para VR
@app.route('/vr/<especialidad_id>/<area_id>')
def vr_view(especialidad_id, area_id):
    """Renderiza la vista VR para un área específica"""
    if especialidad_id in ESPECIALIDADES_DB:
        especialidad = ESPECIALIDADES_DB[especialidad_id]
        if area_id in especialidad['areas']:
            area_info = especialidad['areas'][area_id].copy()
            area_info['especialidad'] = especialidad
            return render_template('vr_view.html', area=area_info)
    return render_template('error.html', mensaje='Área no encontrada'), 404

@app.route('/vr/tour-completo')
def vr_tour_completo():
    """Tour virtual completo del campus"""
    return render_template('vr_tour.html', especialidades=ESPECIALIDADES_DB, plantel=PLANTEL_INFO)

# Configuración y ajustes
@app.route('/api/settings', methods=['GET', 'POST'])
def handle_settings():
    """Maneja la configuración de la aplicación"""
    if request.method == 'POST':
        settings = request.get_json()
        # Aquí guardarías la configuración en una base de datos real
        return jsonify({'status': 'success', 'message': 'Configuración actualizada'})
    
    # Retorna la configuración actual
    default_settings = {
        'graphics_quality': 'medium',
        'sound_enabled': True,
        'language': 'es'
    }
    return jsonify(default_settings)

# Rutas para archivos estáticos específicos
@app.route('/static/<path:filename>')
def serve_static(filename):
    """Sirve archivos estáticos desde la carpeta static"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Manejo de errores
@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', mensaje='Página no encontrada'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('error.html', mensaje='Error interno del servidor'), 500

@app.route('/manifest.json')
def manifest_json():
    return send_file('manifest.json', mimetype='application/manifest+json')

@app.route('/manifest.webmanifest')
def manifest_webmanifest():
    return send_file('manifest.json', mimetype='application/manifest+json')

@app.route('/sw.js')
def sw_js():
    return send_file('sw.js', mimetype='application/javascript')

if __name__ == '__main__':
    # Asegurarse de que existe la carpeta static
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Iniciar la aplicación en modo debug con puerto 8080 (menos restrictivo)
    print("\n" + "=" * 52)
    print("SERVIDOR CETIS 1 - RA")
    print("=" * 52)
    lan_ip = get_lan_ip()
    if lan_ip:
        print("Celular: http://{}:8080".format(lan_ip))
    else:
        print("No se detecto la IP de red; consulta 'ipconfig' para encontrarla.")
    print("PC:      http://127.0.0.1:8080")
    print("Red:     http://{}:8080".format(lan_ip) if lan_ip else "")
    print("=" * 52 + "\n")
    app.run(debug=False, host='0.0.0.0', port=8080)