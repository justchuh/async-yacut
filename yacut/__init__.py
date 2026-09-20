from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from settings import Config

app = Flask(__name__, static_folder='static', static_url_path='')
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

from . import api_views, views, cli_commands, error_handlers
from . import models  # noqa: F401 - нужно, чтобы Flask-Migrate видел модели