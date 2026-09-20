from flask import jsonify, request, url_for
from werkzeug.datastructures import MultiDict

from . import app, db
from .error_handlers import InvalidAPIUsage
from .forms import URLMapForm
from .models import URLMapLink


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

    if form.custom_id.data:
        exist_short_url = URLMapLink.query.filter_by(
            short=form.custom_id.data).first()
        if exist_short_url or form.custom_id.data == 'files':
            raise InvalidAPIUsage(
                'Предложенный вариант короткой ссылки уже существует.')

        url_map = URLMapLink(
            original=form.original_link.data,
            short=form.custom_id.data,
        )
    else:
        url_map = URLMapLink(original=form.original_link.data)

    db.session.add(url_map)
    db.session.commit()
    return jsonify(
        url=url_map.original,
        short_link=url_for(
            'redirect_links', short_link=url_map.short, _external=True
        ),
    ), 201


@app.route('/api/id/<string:short_id>', methods=['GET'])
def get_original_link(short_id):
    url_map = URLMapLink.query.filter_by(short=short_id).first()
    if url_map is None:
        raise InvalidAPIUsage('Указанный id не найден', 404)
    return jsonify(url=url_map.original), 200
