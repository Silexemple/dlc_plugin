from flask import current_app
from .views import dlc_ext
from .views_api import dlc_api

def register_extension(app):
    app.register_blueprint(dlc_ext)
    app.register_blueprint(dlc_api)