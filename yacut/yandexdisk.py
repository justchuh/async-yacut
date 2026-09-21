import asyncio
import os
from urllib.parse import unquote

import aiohttp
import requests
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


async def upload_file_and_get_url(session, file):
    file_path = f'app:/{file.filename}'
    payload = {
        'path': file_path,
        'overwrite': 'True'
    }
    async with session.get(
        REQUEST_UPLOAD_URL,
        headers=AUTH_HEADER,
        params=payload,
    ) as response:
        upload_url = (await response.json())['href']
    async with session.put(upload_url, data=file.read()) as response:
        location = response.headers['Location']
        location = unquote(location)  # декодировать %20 и т.п.
        location = location.replace('/disk', '')   # убрать префикс /disk
        link = await get_link_for_download_file(session, location)
    return link


async def get_link_for_download_file(session, locatoins_file):
    async with session.get(
        DOWNLOAD_LINK_URL,

        headers=AUTH_HEADER,
        params={
            'path': locatoins_file
        }
    ) as response:
        link = (await response.json())['href']
    return link


async def upload_files_on_yandexdisk(files):
    tasks = []
    urls = []
    async with aiohttp.ClientSession() as session:
        for file in files:
            tasks.append(
                asyncio.ensure_future(upload_file_and_get_url(session, file))
            )
        urls = await asyncio.gather(*tasks)
    return urls
