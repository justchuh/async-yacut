import re

from flask import jsonify, request, url_for
from werkzeug.datastructures import MultiDict

from . import app, db
from .constants import (
    MAX_LENGTH_SHORT_LINK,
    NOT_ALLOWED_SHORT_LINKS,
    SHORT_LINK_PATTERN,
)
from .error_handlers import InvalidAPIUsage
from .forms import URLMapForm
from .models import URLMap


def validate_custom_id(custom_id):
    """Проверяет пользовательский вариант короткой ссылки."""
    if not custom_id:
        return
    if (len(custom_id) > MAX_LENGTH_SHORT_LINK
            or not re.fullmatch(SHORT_LINK_PATTERN, custom_id)):
        raise InvalidAPIUsage(
            'Указано недопустимое имя для короткой ссылки')
    if (custom_id in NOT_ALLOWED_SHORT_LINKS
            or URLMap.get_on_short_link(custom_id)):
        raise InvalidAPIUsage(
            'Предложенный вариант короткой ссылки уже существует.')


@app.route('/api/id/', methods=['POST'])
def create_short_link():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise InvalidAPIUsage('Отсутствует тело запроса')

    formdata = MultiDict()
    if 'url' in data:
        formdata.add('original_link', str(data['url']))
    if data.get('custom_id') is not None:
        formdata.add('custom_id', str(data['custom_id']))

    form = URLMapForm(formdata=formdata, meta={'csrf': False})
    if not form.validate():
        raise InvalidAPIUsage(next(iter(form.errors.values()))[0])

    validate_custom_id(form.custom_id.data)

    if form.custom_id.data:
        url_map = URLMap(
            original=form.original_link.data,
            short=form.custom_id.data,
        )
    else:
        url_map = URLMap(original=form.original_link.data)

    db.session.add(url_map)
    db.session.commit()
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
