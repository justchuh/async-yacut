import random
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from . import db
from .constants import (
    ALF_FOR_SHORT_LINK,
    COUNT_ELEMENTS_IN_SHORT,
)


def get_unique_short_id():
    for _ in range(5):
        random_short = ''.join(random.choices(
            ALF_FOR_SHORT_LINK, k=COUNT_ELEMENTS_IN_SHORT
        ))
        if not URLMap.query.filter_by(short=random_short).first():
            break
    else:
        raise IntegrityError(
            "не получилось сгенерировать ссылку попробуйте еще")
    return random_short


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String)
    short = db.Column(db.String(16), default=get_unique_short_id, unique=True)
    timestamp = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    @classmethod
    def get_on_short_link(cls, short):
        return cls.query.filter_by(short=short).first()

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
