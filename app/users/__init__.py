from flask import Blueprint

users_bp = Blueprint('users', __name__,
                     template_folder='templates',
                     static_folder='../static',  # якщо потрібно
                     static_url_path='/static')

from . import views  # імпорт видів
