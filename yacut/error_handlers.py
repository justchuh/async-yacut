from flask import jsonify, render_template, request

from . import app


class InvalidAPIUsage(Exception):
    """Исключение для ошибок API: текст и статус-код по спецификации."""

    status_code = 400

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.message = message
        if status_code is not None:
            self.status_code = status_code


@app.errorhandler(InvalidAPIUsage)
def handle_invalid_api_usage(error):
    return jsonify(message=error.message), error.status_code


@app.errorhandler(400)
def handle_bad_request(error):
    if request.path.startswith('/api'):
        return jsonify(
            message='Отсутствует тело запроса'
        ), 400
    return render_template('400.html'), 400


@app.errorhandler(404)
def handle_page_not_found(error):
    if request.path.startswith('/api'):
        return jsonify(
            message='Указанный id не найден'
        ), 404
    return render_template('404.html'), 404


@app.errorhandler(500)
def handle_internal_server_error(error):
    if request.path.startswith('/api'):
        return jsonify(
            message='Внутренняя ошибка сервера'
        ), 500
    return render_template('500.html'), 500
