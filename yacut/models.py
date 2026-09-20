from datetime import datetime
import random
import string
from yacut import db
from .constants import COUNT_ELEMENTS_IN_SHORT
from sqlalchemy.exc import IntegrityError


def get_unique_short_id():
    alf_for_short = string.ascii_letters + string.digits

    for _ in range(5):
        random_short = ''.join((
            random.choice(alf_for_short)
            for _ in range(COUNT_ELEMENTS_IN_SHORT)
        ))
        if not URLMapLink.query.filter_by(short=random_short).first():
            break
    else:
        raise IntegrityError(
            "не получилось сгенерировать ссылку попробуйте еще")
    return random_short


class URLMapLink(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String)
    short = db.Column(db.String(16), default=get_unique_short_id, unique=True)
    timestamp = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return dict(
            id=self.id,
            original=self.original,
            short=self.short,
            timestamp=self.timestamp
        )

    def from_dict(self, data):
        for field in ('id', 'original', 'short', 'timestamp'):
            if field in data:
                setattr(self, field, data[field])


class URLImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
