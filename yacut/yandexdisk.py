import os
import requests
import urllib
from dotenv import load_dotenv
API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'

load_dotenv()

DISK_TOKEN = os.environ.get('DISK_TOKEN')

AUTH_HEADER = {
    'Authorization': f'OAuth {DISK_TOKEN}'
}
DISK_INFO_URL = f'{API_HOST}{API_VERSION}/disk/'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'


def get_disk_info():
    response = requests.get(DISK_INFO_URL, headers=AUTH_HEADER)
    return response.json()


def upload_file_and_get_url():
    pass


def get_link_for_download_file():
    pass


def upload_files_on_yandexdisk(files):
    urls = ['', ]
    return urls
