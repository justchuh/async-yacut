from sqlalchemy import inspect

from yacut.models import URLMapLink


def test_fields(_app):
    inspector = inspect(URLMapLink)
    fields = [column.name for column in inspector.columns]
    assert all(field in fields for field in
               ['id', 'original', 'short', 'timestamp']), (
        'В модели `URLMap` не найдены все необходимые поля. '
        'Проверьте модель: в ней должны быть поля `id`, `original`, `short` '
        'и `timestamp`.'
    )
