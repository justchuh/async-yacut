import re
import random
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from .error_handlers import InvalidAPIUsage
from . import db
from .constants import (
    ALF_FOR_SHORT_LINK,
    COUNT_ELEMENTS_IN_SHORT,
    MAX_LENGTH_SHORT_LINK,
    LINK_REGEN_ATTEMPTS,
    SHORT_LINK_PATTERN,
    NOT_ALLOWED_SHORT_LINKS
)


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String)
    short = db.Column(
        db.String(MAX_LENGTH_SHORT_LINK),
        unique=True
    )
    timestamp = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __init__(self, original, short=None):
        self.original = original
        self.short = short

    def save(self):
        """Валидирует атрибуты объекта и сохраняет его в базу данных."""
        if not self.original:
            raise InvalidAPIUsage('"url" является обязательным полем!')
        if self.short:
            self.validate_custom_id(self.short)
        else:
            self.short = self.get_unique_short_id()
        db.session.add(self)
        db.session.commit()

    # Я изучил разницу и принял решение
    # Что везде лучше использовать classmethod
    # Так как везде либо запрос к БД
    # либо используется сама модель, для
    # поддержки наследования в последствии
    # лучше оставить так
    @classmethod
    def get_on_short_link(cls, short):
        return cls.query.filter_by(short=short).first()

    @classmethod
    def get_unique_short_id(cls):
        for _ in range(LINK_REGEN_ATTEMPTS):
            random_short = ''.join(random.choices(
                ALF_FOR_SHORT_LINK, k=COUNT_ELEMENTS_IN_SHORT
            ))
            if not cls.get_on_short_link(random_short):
                break
        else:
            raise IntegrityError(
                "не получилось сгенерировать ссылку попробуйте еще")
        return random_short

    @classmethod
    def validate_custom_id(cls, custom_id):
        """Проверяет пользовательский вариант короткой ссылки."""
        if not custom_id:
            return
        if (len(custom_id) > MAX_LENGTH_SHORT_LINK
                or not re.fullmatch(SHORT_LINK_PATTERN, custom_id)):
            raise InvalidAPIUsage(
                'Указано недопустимое имя для короткой ссылки')
        if (custom_id in NOT_ALLOWED_SHORT_LINKS
                or cls.get_on_short_link(custom_id)):
            raise InvalidAPIUsage(
                'Предложенный вариант короткой ссылки уже существует.')

    def to_dict(self):
        return dict(
            id=self.id,
            original=self.original,
            short=self.short,
            timestamp=self.timestamp
        )

    def from_dict(self, data):
        self.id = data.get('id', self.id)
        self.original = data.get('original', self.original)
        self.short = data.get('short', self.short)
        self.timestamp = data.get('timestamp', self.timestamp)
