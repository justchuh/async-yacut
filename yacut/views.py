import asyncio
from flask import abort, flash, redirect, render_template
from . import app, db
from .forms import URLMapForm, FileForm
from .models import URLMapLink
from .yandexdisk import upload_files_on_yandexdisk


@app.route('/', methods=['GET', 'POST'])
def index_view():
    form = URLMapForm()
    if form.validate_on_submit():
        if form.custom_id.data:
            url_map_link = URLMapLink(
                original=form.original_link.data,
                short=form.custom_id.data,
            )
        else:
            url_map_link = URLMapLink(
                original=form.original_link.data,
            )
        db.session.add(url_map_link)
        db.session.commit()
        return render_template('index.html', form=form,
                               short_link=url_map_link)
    for field_errors in form.errors.values():
        for error in field_errors:
            flash(error)
    return render_template('index.html', form=form)


@app.route('/<short_link>')
def redirect_links(short_link):
    url_map = URLMapLink.query.filter_by(short=short_link).first()
    if url_map is None:
        abort(404)
    return redirect(url_map.original)


@app.route('/files', methods=['GET', 'POST'])
def load_files_page():
    form = FileForm()
    if form.validate_on_submit():
        links = asyncio.run(upload_files_on_yandexdisk(form.files.data))
        files = []
        for source, link in zip(form.files.data, links):
            file_short_url = URLMapLink(
                original=link,
            )
            db.session.add(file_short_url)
            files.append({'name': source.filename, 'link': file_short_url})
        db.session.commit()
        return render_template(
            'load_files.html',
            form=form,
            files=files
        )
    return render_template('load_files.html', form=form)
