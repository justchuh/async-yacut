from flask import redirect, render_template, url_for, flash, abort
from . import app, db
from .forms import URLMapForm, FileForm
from .models import URLMapLink
from .yandexdisk import upload_files_on_yandexdisk, get_link_for_download_file, get_disk_info


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    if form.validate_on_submit():
        short_link = form.short_link.data
        if short_link:
            exist_short_url = URLMapLink.query.filter_by(
                short=short_link).first()
            if exist_short_url or short_link == 'files':
                flash('Предложенный вариант короткой ссылки уже существует.')
                return render_template('index.html', form=form)

            url_map_link = URLMapLink(
                original=form.original_link.data,
                short=short_link,
            )
        else:
            url_map_link = URLMapLink(
                original=form.original_link.data,
            )
        db.session.add(url_map_link)
        db.session.commit()
        return render_template('index.html', form=form,
                               short_link=url_map_link)
    return render_template('index.html', form=form)


@app.route('/<short_link>')
def redirect_links(short_link):
    url_map = URLMapLink.query.filter_by(short=short_link).first()
    if url_map is None:
        abort(404)   # или render_template('404.html'), 404
    return redirect(url_map.original)


@app.route('/files', methods=['GET', 'POST'])
def load_files_page():
    form = FileForm()
    if form.validate_on_submit():
        files = upload_files_on_yandexdisk(form.files.data)
        urlmaps = []
        for path_file in files:
            file_short_url = URLMapLink(
                original=path_file,
            )
            db.session.add(file_short_url)
            db.session.commit()
            urlmaps.append(file_short_url)
        return render_template(
            'load_files.html',
            form=form,
            files=urlmaps
        )
    return render_template('load_files.html', form=form)
