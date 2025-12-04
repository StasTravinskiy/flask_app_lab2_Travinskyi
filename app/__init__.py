from flask import Flask

def create_app():
    app = Flask(__name__, instance_relative_config=False)

    app.config.from_mapping(
        SECRET_KEY="dev",  # змінити у production
    )

    from .views import main_bp
    app.register_blueprint(main_bp)

    from .users import users_bp
    app.register_blueprint(users_bp, url_prefix="/users")  # приклад префіксу /users

    from .products import products_bp
    app.register_blueprint(products_bp, url_prefix="/products")

    return app
