# Configuración avanzada para RA-CETIS1
# Este archivo contiene toda la configuración del sistema

from datetime import datetime
import json

# Configuración general del plantel
PLANTEL_CONFIG = {
    'info_basica': {
        'nombre_completo': 'Centro de Estudios Tecnológicos Industrial y de Servicios No. 1',
        'nombre_corto': 'CETIS 1',
        'codigo_plantel': 'CETIS001',
        'direccion_completa': 'Av. Tecnológico 1500, Col. Industrial, Guadalajara, Jalisco, C.P. 44900',
        'coordenadas_centro': {'lat': 20.659699, 'lng': -103.349609},
        'telefono_principal': '33-3678-4500',
        'email_institucional': 'contacto@cetis1.edu.mx',
        'sitio_web': 'https://www.cetis1.edu.mx',
        'fecha_fundacion': datetime(1971, 9, 15),
        'tipo_institucion': 'Educación Media Superior Tecnológica - Preparatoria'
    },
    
    'estadisticas': {
        'total_estudiantes': 1250,
        'total_docentes': 85,
        'total_administrativos': 25,
        'total_especialidades': 9,
        'total_edificios': 9,
        'total_laboratorios': 15,
        'total_talleres': 12,
        'superficie_campus': '15,000 m²'
    },
    
    'horarios_operacion': {
        'turno_matutino': {'inicio': '07:00', 'fin': '13:30'},
        'turno_vespertino': {'inicio': '14:00', 'fin': '20:30'},
        'dias_laborales': ['lunes', 'martes', 'miercoles', 'jueves', 'viernes'],
        'dias_especiales': {
            'sabados_administrativos': {'inicio': '08:00', 'fin': '14:00'},
            'examenes_extraordinarios': 'Según calendario académico'
        }
    },
    
    'contactos_importantes': {
        'direccion': {'nombre': 'Dr. María González', 'ext': '101'},
        'subdirecion_academica': {'nombre': 'Ing. Carlos Hernández', 'ext': '102'},
        'subdirecion_administrativa': {'nombre': 'Lic. Ana Rodríguez', 'ext': '103'},
        'servicios_escolares': {'nombre': 'Lic. Pedro Martínez', 'ext': '104'},
        'coordinacion_vinculacion': {'nombre': 'Ing. Laura Sánchez', 'ext': '105'}
    }
}

# Configuración de especialidades técnicas
ESPECIALIDADES_CONFIG = {
    'electricidad': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Electricidad',
            'clave_especialidad': 'ELEC-01',
            'duracion_semestres': 6,
            'creditos_totales': 312,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-001/2020'
        },
        'perfil_egreso': [
            'Instalar y mantener sistemas eléctricos residenciales e industriales',
            'Diagnosticar fallas en equipos eléctricos',
            'Aplicar normativas de seguridad eléctrica',
            'Diseñar instalaciones eléctricas básicas'
        ],
        'campo_laboral': [
            'Empresas de construcción',
            'Industrias manufactureras',
            'Empresas de servicios eléctricos',
            'Consultoría eléctrica independiente'
        ],
        'coordinador': {
            'nombre': 'Ing. Roberto Silva',
            'email': 'roberto.silva@cetis1.edu.mx',
            'telefono': 'ext. 201'
        }
    },
    
    'programacion': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Programación',
            'clave_especialidad': 'PROG-01',
            'duracion_semestres': 6,
            'creditos_totales': 318,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-002/2020'
        },
        'perfil_egreso': [
            'Desarrollar aplicaciones web y móviles',
            'Administrar bases de datos',
            'Implementar soluciones de software',
            'Realizar mantenimiento a sistemas informáticos'
        ],
        'campo_laboral': [
            'Empresas de desarrollo de software',
            'Departamentos de IT empresariales',
            'Consultoría en tecnologías de información',
            'Desarrollo freelance'
        ],
        'coordinador': {
            'nombre': 'Ing. Patricia López',
            'email': 'patricia.lopez@cetis1.edu.mx',
            'telefono': 'ext. 202'
        }
    },
    
    'mecatronica': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Mecatrónica',
            'clave_especialidad': 'MECA-01',
            'duracion_semestres': 6,
            'creditos_totales': 324,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-003/2020'
        },
        'perfil_egreso': [
            'Mantener sistemas automatizados industriales',
            'Programar controladores lógicos programables (PLC)',
            'Integrar sistemas mecánicos y electrónicos',
            'Realizar diagnósticos de fallas en equipos automatizados'
        ],
        'campo_laboral': [
            'Industria automotriz',
            'Industria alimentaria',
            'Empresas de automatización',
            'Mantenimiento industrial'
        ],
        'coordinador': {
            'nombre': 'Ing. Fernando Morales',
            'email': 'fernando.morales@cetis1.edu.mx',
            'telefono': 'ext. 203'
        }
    },
    
    'automotriz': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Mantenimiento Automotriz',
            'clave_especialidad': 'AUTO-01',
            'duracion_semestres': 6,
            'creditos_totales': 315,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-004/2020'
        },
        'perfil_egreso': [
            'Diagnosticar y reparar sistemas automotrices',
            'Realizar mantenimiento preventivo y correctivo',
            'Operar equipos de diagnóstico especializados',
            'Aplicar normativas de seguridad automotriz'
        ],
        'campo_laboral': [
            'Talleres mecánicos especializados',
            'Agencias automotrices',
            'Empresas de transporte',
            'Taller propio'
        ],
        'coordinador': {
            'nombre': 'Ing. Alejandro Ruiz',
            'email': 'alejandro.ruiz@cetis1.edu.mx',
            'telefono': 'ext. 204'
        }
    },
    
    'electromovilidad': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Electromovilidad',
            'clave_especialidad': 'ELMO-01',
            'duracion_semestres': 6,
            'creditos_totales': 321,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-005/2023'
        },
        'perfil_egreso': [
            'Mantener vehículos eléctricos e híbridos',
            'Instalar sistemas de carga eléctrica',
            'Diagnosticar baterías y sistemas de propulsión',
            'Implementar tecnologías sustentables'
        ],
        'campo_laboral': [
            'Concesionarias de vehículos eléctricos',
            'Empresas de movilidad sustentable',
            'Instalación de infraestructura de carga',
            'Consultoría en electromovilidad'
        ],
        'coordinador': {
            'nombre': 'Ing. Sofía Mendoza',
            'email': 'sofia.mendoza@cetis1.edu.mx',
            'telefono': 'ext. 205'
        }
    },
    
    'inteligencia_artificial': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Inteligencia Artificial',
            'clave_especialidad': 'IA-01',
            'duracion_semestres': 6,
            'creditos_totales': 327,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-006/2023'
        },
        'perfil_egreso': [
            'Desarrollar algoritmos de machine learning',
            'Implementar sistemas de visión artificial',
            'Crear chatbots y asistentes virtuales',
            'Analizar grandes volúmenes de datos'
        ],
        'campo_laboral': [
            'Empresas de tecnología',
            'Startups de IA',
            'Departamentos de innovación',
            'Investigación y desarrollo'
        ],
        'coordinador': {
            'nombre': 'Dr. Miguel Ángel Torres',
            'email': 'miguel.torres@cetis1.edu.mx',
            'telefono': 'ext. 206'
        }
    },
    
    'soporte_computo': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Soporte y Mantenimiento de Equipo de Cómputo',
            'clave_especialidad': 'SMEC-01',
            'duracion_semestres': 6,
            'creditos_totales': 309,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-007/2020'
        },
        'perfil_egreso': [
            'Mantener y reparar equipos de cómputo',
            'Administrar redes locales',
            'Brindar soporte técnico a usuarios',
            'Instalar y configurar software'
        ],
        'campo_laboral': [
            'Empresas de soporte técnico',
            'Departamentos de IT',
            'Tiendas de computadoras',
            'Servicio técnico independiente'
        ],
        'coordinador': {
            'nombre': 'Ing. Diana Castillo',
            'email': 'diana.castillo@cetis1.edu.mx',
            'telefono': 'ext. 207'
        }
    },
    
    'robotica': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Robótica y Automatización',
            'clave_especialidad': 'ROBO-01',
            'duracion_semestres': 6,
            'creditos_totales': 330,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-008/2023'
        },
        'perfil_egreso': [
            'Programar y operar robots industriales',
            'Diseñar sistemas automatizados',
            'Mantener equipos robóticos',
            'Implementar soluciones de Industry 4.0'
        ],
        'campo_laboral': [
            'Industria manufacturera',
            'Empresas de automatización',
            'Robótica de servicios',
            'Investigación en robótica'
        ],
        'coordinador': {
            'nombre': 'Ing. Carlos Jiménez',
            'email': 'carlos.jimenez@cetis1.edu.mx',
            'telefono': 'ext. 208'
        }
    },
    
    'comercio_internacional': {
        'info_academica': {
            'nombre_oficial': 'Técnico en Comercio Internacional y Aduanas',
            'clave_especialidad': 'CIA-01',
            'duracion_semestres': 6,
            'creditos_totales': 306,
            'modalidad': 'Escolarizada',
            'reconocimiento_sep': 'RVOE-BC-009/2020'
        },
        'perfil_egreso': [
            'Gestionar operaciones de comercio exterior',
            'Realizar trámites aduaneros',
            'Coordinar logística internacional',
            'Aplicar normativas de comercio internacional'
        ],
        'campo_laboral': [
            'Empresas importadoras/exportadoras',
            'Agencias aduanales',
            'Empresas de logística',
            'Consultoría en comercio exterior'
        ],
        'coordinador': {
            'nombre': 'Lic. Verónica Guerrero',
            'email': 'veronica.guerrero@cetis1.edu.mx',
            'telefono': 'ext. 209'
        }
    }
}

# Configuración de equipamiento por especialidad
EQUIPAMIENTO_CONFIG = {
    'laboratorio_computo': {
        'computadoras_hp': {'cantidad': 30, 'modelo': 'HP EliteDesk 800', 'specs': 'Intel i5, 8GB RAM, 256GB SSD'},
        'computadoras_dell': {'cantidad': 28, 'modelo': 'Dell OptiPlex 7080', 'specs': 'Intel i7, 16GB RAM, 512GB SSD'},
        'servidores': {'cantidad': 4, 'modelo': 'Dell PowerEdge R740', 'specs': 'Xeon Silver, 32GB RAM, 2TB RAID'},
        'proyectores': {'cantidad': 8, 'modelo': 'Epson PowerLite', 'specs': 'Full HD, 3500 lumens'},
        'switches': {'cantidad': 12, 'modelo': 'Cisco Catalyst 2960', 'specs': '24 puertos Gigabit'},
        'ups': {'cantidad': 6, 'modelo': 'APC Smart-UPS', 'specs': '3000VA/2700W'}
    },
    
    'taller_electricidad': {
        'multimetros': {'cantidad': 25, 'modelo': 'Fluke 87V', 'specs': 'True RMS, CAT IV'},
        'fuentes_poder': {'cantidad': 15, 'modelo': 'Keysight E3631A', 'specs': '0-25V, 1A'},
        'osciloscopios': {'cantidad': 8, 'modelo': 'Tektronix TBS1052B', 'specs': '50MHz, 2 canales'},
        'tableros_didacticos': {'cantidad': 12, 'modelo': 'Panel educativo', 'specs': 'Instalaciones residenciales'},
        'herramientas_mano': {'cantidad': 100, 'modelo': 'Klein Tools', 'specs': 'Kit electricista profesional'}
    },
    
    'laboratorio_mecatronica': {
        'plcs': {'cantidad': 20, 'modelo': 'Siemens S7-1200', 'specs': 'CPU 1214C AC/DC/RLY'},
        'brazos_roboticos': {'cantidad': 4, 'modelo': 'KUKA KR 6 R900', 'specs': '6 ejes, 6kg payload'},
        'sensores_industriales': {'cantidad': 50, 'modelo': 'Sick WL100', 'specs': 'Sensores diversos'},
        'actuadores_neumaticos': {'cantidad': 30, 'modelo': 'Festo DSBC', 'specs': 'Cilindros neumáticos'},
        'hmi': {'cantidad': 10, 'modelo': 'Siemens KTP700', 'specs': 'Pantalla táctil 7"'}
    }
}

# Configuración de realidad aumentada y virtual
AR_VR_CONFIG = {
    'ar_markers': {
        'patron_principal': {
            'archivo': 'patterns/cetis-main.patt',
            'tamaño': '50mm x 50mm',
            'ubicacion': 'Entrada principal'
        },
        'especialidades': {
            'electricidad': 'patterns/elec-marker.patt',
            'programacion': 'patterns/prog-marker.patt',
            'mecatronica': 'patterns/meca-marker.patt',
            'automotriz': 'patterns/auto-marker.patt',
            'electromovilidad': 'patterns/elmo-marker.patt',
            'ia': 'patterns/ia-marker.patt',
            'soporte': 'patterns/soporte-marker.patt',
            'robotica': 'patterns/robo-marker.patt',
            'comercio': 'patterns/comercio-marker.patt'
        }
    },
    
    'vr_scenes': {
        'calidad_alta': {
            'resolucion': '2160x1200',
            'fps': 90,
            'formato_modelo': 'GLTF 2.0',
            'texturas': '4K'
        },
        'calidad_media': {
            'resolucion': '1440x900',
            'fps': 60,
            'formato_modelo': 'GLTF 2.0',
            'texturas': '2K'
        },
        'calidad_baja': {
            'resolucion': '1024x768',
            'fps': 30,
            'formato_modelo': 'GLTF 2.0',
            'texturas': '1K'
        }
    },
    
    'dispositivos_compatibles': {
        'ar': ['Android 7.0+', 'iOS 11.0+', 'Chrome 81+', 'Safari 13+'],
        'vr': ['Oculus Quest', 'HTC Vive', 'Samsung Gear VR', 'Cardboard']
    }
}

# Configuración de API endpoints
API_CONFIG = {
    'version': 'v1',
    'base_url': '/api',
    'rate_limiting': {
        'requests_per_minute': 60,
        'requests_per_hour': 1000
    },
    'endpoints': {
        'especialidades': '/especialidades',
        'areas': '/areas',
        'mapa': '/mapa',
        'buscar': '/buscar',
        'ar_markers': '/ar/markers',
        'vr_scenes': '/vr/scenes',
        'estadisticas': '/stats'
    }
}

# Función para obtener configuración como JSON
def get_config_json():
    """Retorna toda la configuración como JSON serializable"""
    config = {
        'plantel': PLANTEL_CONFIG,
        'especialidades': ESPECIALIDADES_CONFIG,
        'equipamiento': EQUIPAMIENTO_CONFIG,
        'ar_vr': AR_VR_CONFIG,
        'api': API_CONFIG,
        'version_sistema': '2.0.0',
        'fecha_actualizacion': datetime.now().isoformat()
    }
    return json.dumps(config, default=str, indent=2, ensure_ascii=False)

# Función para validar configuración
def validar_configuracion():
    """Valida que la configuración esté completa y sea coherente"""
    errores = []
    
    # Validar que todas las especialidades tengan coordinador
    for esp_id, especialidad in ESPECIALIDADES_CONFIG.items():
        if 'coordinador' not in especialidad:
            errores.append(f"Especialidad {esp_id} no tiene coordinador asignado")
    
    # Validar que los horarios sean coherentes
    inicio_mat = datetime.strptime(PLANTEL_CONFIG['horarios_operacion']['turno_matutino']['inicio'], '%H:%M')
    fin_mat = datetime.strptime(PLANTEL_CONFIG['horarios_operacion']['turno_matutino']['fin'], '%H:%M')
    
    if inicio_mat >= fin_mat:
        errores.append("Horario matutino incoherente")
    
    return errores if errores else True

if __name__ == "__main__":
    # Pruebas de configuración
    resultado_validacion = validar_configuracion()
    if resultado_validacion is True:
        print("✅ Configuración válida")
        print(f"📊 Total de especialidades: {len(ESPECIALIDADES_CONFIG)}")
        print(f"📍 Ubicación central: {PLANTEL_CONFIG['info_basica']['coordenadas_centro']}")
    else:
        print("❌ Errores en configuración:")
        for error in resultado_validacion:
            print(f"  - {error}")