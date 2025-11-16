import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:123456@localhost/todolist_flask'
    SQLALCHEMY_TRACK_MODIFICATIONS = False