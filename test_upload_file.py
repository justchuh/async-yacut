import os
import urllib

import requests
from dotenv import load_dotenv

API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'

load_dotenv()
DISK_TOKEN = os.environ.get('DISK_TOKEN')

AUTH_HEADERS = {'Authorization': f'OAuth {DISK_TOKEN}'}

payload = {
    'path': f'app:/filename.txt',
    'overwrite': 'True'
}
response = requests.get(
    headers=AUTH_HEADERS,
    params=payload,
    url=REQUEST_UPLOAD_URL
)

upload_url = response.json()['href']

with open('filename.txt', 'rb') as file:
    response = requests.put(
        data=file,
        url=upload_url,
    )

# Расположение файла находится в заголовке Location.
location = response.headers['Location']
# Декодировать строку при помощи модуля urllib.
location = urllib.parse.unquote(location)
# Убрать первую часть расположения файла /disk,
# она не понадобится.
location = location.replace('/disk', '')
print(location)
