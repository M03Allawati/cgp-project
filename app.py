from flask import Flask, redirect, url_for
from flask_login import LoginManager
from config import Config
from models import db, User
from routes import auth_bp, dashboard_bp, goals_bp, careers_bp, mentors_bp, messages_bp, admin_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # init extensions
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view     = 'auth.login'
    login_manager.login_message  = 'Please log in to access this page.'
    login_manager.login_message_category = 'warning'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(goals_bp)
    app.register_blueprint(careers_bp)
    app.register_blueprint(mentors_bp)
    app.register_blueprint(messages_bp)
    app.register_blueprint(admin_bp)

    @app.route('/')
    def home():
        return redirect(url_for('auth.login'))

    @app.errorhandler(404)
    def not_found(e):
        return '<h2>404 – Page not found</h2><a href="/">Go home</a>', 404

    @app.errorhandler(403)
    def forbidden(e):
        return '<h2>403 – Forbidden</h2>', 403

    return app


if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
