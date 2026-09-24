import random
import re
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from . import db
from .constants import (
    ALF_FOR_SHORT_LINK,
    COUNT_ELEMENTS_IN_SHORT,
    LINK_REGEN_ATTEMPTS,
    MAX_LENGTH_SHORT_LINK,
    NOT_ALLOWED_SHORT_LINKS,
    SHORT_LINK_PATTERN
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
        if not isinstance(self.original, str) or not self.original:
            raise ValueError('"url" является обязательным полем!')
        if self.short:
            error = self.validate_custom_id(self.short)
            if error:
                raise ValueError(error)
        else:
            short = self.get_unique_short_id()
            if short is None:
                raise ValueError(
                    'не получилось сгенерировать ссылку попробуйте еще')
            self.short = short
        db.session.add(self)
        try:
            db.session.commit()
        except IntegrityError as error:
            db.session.rollback()
            raise ValueError(
                'Предложенный вариант короткой ссылки уже существует.'
            ) from error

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
                return random_short
        return None

    @classmethod
    def validate_custom_id(cls, custom_id):
        if not custom_id:
            return None
        if (not isinstance(custom_id, str)
                or len(custom_id) > MAX_LENGTH_SHORT_LINK
                or not re.fullmatch(SHORT_LINK_PATTERN, custom_id)):
            return 'Указано недопустимое имя для короткой ссылки'
        if (custom_id in NOT_ALLOWED_SHORT_LINKS
                or cls.get_on_short_link(custom_id)):
            return 'Предложенный вариант короткой ссылки уже существует.'
        return None
