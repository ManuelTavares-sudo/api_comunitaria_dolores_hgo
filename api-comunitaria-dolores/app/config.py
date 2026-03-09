"""
Configuración mejorada usando variables de entorno.
Esto permite tener diferentes configuraciones sin modificar código.
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env (solo desarrollo)
load_dotenv()


class Config:
    """Configuración base"""
    # Información del proyecto
    PROJECT_NAME = "API Comunitaria Dolores Hidalgo"
    API_VERSION = "v1"

    # Seguridad
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-do-not-use-in-production')

    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/api.log')

    # Base de datos
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 10,
        'pool_recycle': 3600,
        'pool_pre_ping': True,
    }

    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    # Base de datos de desarrollo
    DATABASE_URL = os.getenv(
        'DATABASE_URL',
        'postgresql://admin:desarrollo123@localhost:5432/api_comunitaria'
    )
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    FLASK_CONFIG = 'dev'


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    # En producción, forzar valores seguros
    SECRET_KEY = os.getenv('SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY debe estar definida en producción")

    DATABASE_URL = os.getenv('DATABASE_URL')
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL debe estar definida en producción")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    FLASK_CONFIG = 'prod'


class TestingConfig(Config):
    """Configuración para pruebas"""
    TESTING = True
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    DATABASE_URL = os.getenv('TEST_DATABASE_URL', 'sqlite:///:memory:')
    FLASK_CONFIG = 'test'


# Mapa de configuraciones
config_by_name = {
    'dev': DevelopmentConfig,
    'prod': ProductionConfig,
    'test': TestingConfig
}

# Obtener configuración activa
active_config = config_by_name.get(
    os.getenv('FLASK_CONFIG', 'dev'),
    DevelopmentConfig
)
