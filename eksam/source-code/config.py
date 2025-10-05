import os


class Config:
    SECRET_KEY = "fdsafasd"
    UPLOAD_FOLDER = "image_pool"
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    
    
    DATABASE_TYPE = "sqlite"  
    USER_DB = "database_file/users.db"
    NOTE_DB = "database_file/notes.db"
    IMAGE_DB = "database_file/images.db"


class DevelopmentConfig(Config):
    DEBUG = True
    ENV = "development"


class StagingConfig(Config):
    DEBUG = False
    ENV = "staging"
    DATABASE_TYPE = "postgres"
    POSTGRES_USER = os.environ.get("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "postgres")
    POSTGRES_HOST = os.environ.get("POSTGRES_HOST", "postgres")
    POSTGRES_PORT = os.environ.get("POSTGRES_PORT", "5432")
    POSTGRES_DB = os.environ.get("POSTGRES_DB", "flask_app_staging")


class ProductionConfig(Config):
    DEBUG = False
    ENV = "production"
    DATABASE_TYPE = "postgres"
    POSTGRES_USER = os.environ.get("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "postgres")
    POSTGRES_HOST = os.environ.get("POSTGRES_HOST", "postgres")
    POSTGRES_PORT = os.environ.get("POSTGRES_PORT", "5432")
    POSTGRES_DB = os.environ.get("POSTGRES_DB", "flask_app_production")


config = {
    "development": DevelopmentConfig,
    "staging": StagingConfig,
    "production": ProductionConfig,
}

def get_config():
    env = os.environ.get("FLASK_ENV", "development")
    return config.get(env, DevelopmentConfig)