from flask import redirect, render_template, url_for, flash
from . import app, db
from .forms import URLMapForm, ImageForm
from .models import URLMapLink
from .yandexdisk import upload_file_on_yandexdisk, get_link_for_download_file, get_disk_info


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    if form.validate_on_submit():
        short_link = form.short_link.data
        exist_short_url = URLMapLink.query.filter_by(short=short_link).first()
        if exist_short_url or short_link == 'files':
            flash('Предложенный вариант короткой ссылки уже существует.')
            return render_template('index.html', form=form)
        short_link = URLMapLink(
            original=form.original_link.data,
            short=form.short_link.data,
        )
        db.session.add(short_link)
        db.session.commit()
        return render_template('index.html', form=form, short_link=short_link)
    return render_template('index.html', form=form)