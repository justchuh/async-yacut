from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, ValidationError
from wtforms.validators import DataRequired, Optional, URL

from .error_handlers import InvalidAPIUsage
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
        validators=[Optional()],
    )
    submit = SubmitField()

    def validate_custom_id(self, field):
        """Делегирует проверку короткой ссылки в модель `URLMap`."""
        if not field.data:
            return
        try:
            URLMap.validate_custom_id(field.data)
        except InvalidAPIUsage as error:
            raise ValidationError(error.message)


class FileForm(FlaskForm):
    files = MultipleFileField(
        validators=[FileRequired('Выберите хотя бы один файл.'), ]
    )
    submit = SubmitField()
