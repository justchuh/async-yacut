from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, ValidationError
from wtforms.validators import DataRequired, Optional, Regexp, URL

from .constants import SHORT_LINK_PATTERN
from .models import URLMap


class URLMapForm(FlaskForm):
    original_link = StringField(
        'Введите ссылку на ресурс',
        validators=[
            DataRequired(message='"url" является обязательным полем!'),
            URL(message='Ссылка некорректна')
        ])
    custom_id = StringField(
        'Кастомная ссылка',
        validators=[
            Optional(),
            Regexp(
                SHORT_LINK_PATTERN,
                message='Указано недопустимое имя для короткой ссылки',
            ),
        ]
    )
    submit = SubmitField()

    def validate_custom_id(self, field):
        if not field.data:
            return
        exist_custom_id = URLMap.query.filter_by(
            short=field.data
        ).first()
        if exist_custom_id or field.data == 'files':
            raise ValidationError(
                'Предложенный вариант короткой ссылки уже существует.'
            )


class FileForm(FlaskForm):
    files = MultipleFileField(
        validators=[FileRequired('Выберите хотя бы один файл.'), ]
    )
    submit = SubmitField()
