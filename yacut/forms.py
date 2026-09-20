from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Optional, Regexp, URL
from flask_wtf.file import MultipleFileField, FileRequired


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
                r'^[a-zA-Z0-9]{1,16}$',
                message='Указано недопустимое имя для короткой ссылки',
            ),
        ]
    )
    submit = SubmitField()


class FileForm(FlaskForm):
    files = MultipleFileField(
        validators=[FileRequired('Выберите хотя бы один файл.'), ]
    )
    submit = SubmitField()