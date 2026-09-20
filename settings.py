import os


class Config(object):
    SQL_ALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI')
    SECRET_KEY = os.getenv('SECRET_KEY')
    YANDEXDISK_TOKEN = os.getenv('DISK_TOKEN')