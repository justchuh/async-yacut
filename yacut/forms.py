from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import Length, DataRequired, URL, Optional
from .models import URLMapLink
from flask_wtf.file import MultipleFileField, FileAllowed


class URLMapForm(FlaskForm):
    original_link = StringField(
        'Введите ссылку на ресурс',
        validators=[
            DataRequired(),
            URL('Ссылка некорректна')
        ])
    short_link = StringField(
        'Кастомная ссылка',
        validators=[
            Length(max=16),
            Optional()
        ]
    )
    submit = SubmitField()

    # def validate_custom_id(self, field):
    #     exist_custom_id = URLMap.query.filter_by(short=field.data).first()
    #     if exist_custom_id or field.data == 'files':
    #         raise ValidationError(
    #             'Предложенный вариант короткой ссылки уже существует.'
    #         )


class FileForm(FlaskForm):
    files = MultipleFileField(
        # validators=[
        #     FileAllowed(
        #         ['jpg', 'jpeg', 'png', 'gif', 'bmp'],
        #         message=(
        #             'Выберите файлы с расширением '
        #             '.jpg, .jpeg, .png, .gif или .bmp'
        #         )
        #     )
        # ]
    )
    submit = SubmitField()