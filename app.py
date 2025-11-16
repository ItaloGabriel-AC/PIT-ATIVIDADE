
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from controllers.product_controller import product_bp
from controllers.site_controller import site_bp
from controllers.admin_controller import admin_bp
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY','devkey')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafeteria.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Blueprints
app.register_blueprint(site_bp)
app.register_blueprint(product_bp, url_prefix='/products')
app.register_blueprint(admin_bp, url_prefix='/admin')

if __name__ == '__main__':
    # create DB if not exists
    from models.models import init_db
    init_db(app)
    app.run(debug=True)
