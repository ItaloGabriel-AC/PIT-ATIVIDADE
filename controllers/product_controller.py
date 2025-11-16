
from flask import Blueprint, render_template, jsonify, request, session
from models.models import Product
product_bp = Blueprint('product', __name__)

@product_bp.route('/<int:product_id>')
def detail(product_id):
    p = Product.query.get_or_404(product_id)
    return render_template('product.html', produto=p)

@product_bp.route('/api/add_to_cart', methods=['POST'])
def add_to_cart():
    data = request.get_json()
    pid = int(data.get('product_id'))
    qty = int(data.get('qty',1))
    cart = session.get('cart', {})
    cart[str(pid)] = cart.get(str(pid), 0) + qty
    session['cart'] = cart
    return jsonify({'status':'ok','cart':cart})
