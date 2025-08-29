import os

class Config:
    SECRET_KEY = "chave-secreta-aqui"
    SQLALCHEMY_DATABASE_URI = "postgresql://usuario:senha@localhost/cardapio_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    REDIS_URL = "redis://localhost:6379/0"
