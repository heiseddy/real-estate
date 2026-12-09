from flask import Flask,  render_template, request
from .routes import routes
from flask_migrate import Migrate
from .db import db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///real estate.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
migrate = Migrate(app, db)

def create_app():
    app.config["SECRET_KEY"] = "ggfdhnhrfnbfh"
    app.config['Debug'] = True
    app.register_blueprint(routes, url_prefix="/")
    return app

