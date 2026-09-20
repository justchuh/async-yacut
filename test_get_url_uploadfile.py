import os

import requests
from dotenv import load_dotenv

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'

load_dotenv()
DISK_TOKEN = os.environ.get('DISK_TOKEN')

AUTH_HEADERS = {'Authorization': f'OAuth {DISK_TOKEN}'}

payload = {
    # Загрузить файл с названием filename.txt в папку приложения.
    'path': f'app:/filename.txt',
    'overwrite': 'True'  # Если файл существует, перезаписать его.
}
response = requests.get(
    headers=AUTH_HEADERS,  # Заголовок для авторизации.
    params=payload,  # Указать параметры.
    url=REQUEST_UPLOAD_URL
)

print(response.json()['href'])