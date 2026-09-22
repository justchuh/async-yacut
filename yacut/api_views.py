from flask import jsonify, request, url_for

from . import app
from .error_handlers import InvalidAPIUsage
from .models import URLMap


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise InvalidAPIUsage('Отсутствует тело запроса')
    if not data.get('url'):
        raise InvalidAPIUsage('"url" является обязательным полем!')

    custom_id = data.get('custom_id')
    url_map = URLMap(
        original=str(data['url']),
        short=str(custom_id) if custom_id else None,
    )
    url_map.save()
    return jsonify(
        url=url_map.original,
        short_link=url_for(
            'redirect_links', short_link=url_map.short, _external=True
        ),
    ), 201


@app.route('/api/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    url_map = URLMap.get_on_short_link(short_id)
    if url_map is None:
        raise InvalidAPIUsage('Указанный id не найден', 404)
    return jsonify(url=url_map.original), 200
