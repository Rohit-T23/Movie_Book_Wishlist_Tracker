from flask import Flask
from flask_cors import CORS
from app.database import init_db

def create_app():
    app = Flask(__name__)

    CORS(app)
    init_db()

    from app.routes import bp
    app.register_blueprint(bp)

    return app