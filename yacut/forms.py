from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, ValidationError
from wtforms.validators import (
    DataRequired, Length, Optional, Regexp, URL
)

from .constants import MAX_LENGTH_SHORT_LINK, SHORT_LINK_PATTERN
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
            Length(
                max=MAX_LENGTH_SHORT_LINK,
                message='Указано недопустимое имя для короткой ссылки'
            ),
            Regexp(
                regex=SHORT_LINK_PATTERN,
                message='Указано недопустимое имя для короткой ссылки'
            ),
        ])
    submit = SubmitField()

    def validate_custom_id(self, field):
        try:
            URLMap.validate_custom_id(field.data)
        except ValueError as error:
            raise ValidationError(str(error)) from error


class FileForm(FlaskForm):
    files = MultipleFileField(
        validators=[FileRequired('Выберите хотя бы один файл.'), ]
    )
    submit = SubmitField()
