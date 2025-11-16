
from flask import Blueprint, render_template
from models.models import Product

site_bp = Blueprint('site', __name__)

@site_bp.route('/')
def index():
    produtos = Product.query.all()
    return render_template('index.html', produtos=produtos)
