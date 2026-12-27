import os
from dotenv import load_dotenv
load_dotenv()

class BaseConfig:
    JWT_SECRET = os.environ["JWT_SECRET"]
    JWT_TOKEN_LIFETIME_SECONDS = 3600

class DevelopmentConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///development.db",
    )

class TestingConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    TESTING = True

class ProductionConfig(BaseConfig):
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]

config = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
