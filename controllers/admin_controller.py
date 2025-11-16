
from flask import Blueprint, render_template, redirect, url_for, request, flash
from models.models import Product, Category, db

admin_bp = Blueprint('admin', __name__, template_folder='../templates/admin')

@admin_bp.route('/')
def admin_index():
    produtos = Product.query.all()
    return render_template('admin/index.html', produtos=produtos)

@admin_bp.route('/product/new', methods=['GET','POST'])
def new_product():
    if request.method == 'POST':
        nome = request.form['nome']
        preco = request.form['preco']
        descricao = request.form.get('descricao','')
        estoque = int(request.form.get('estoque',0))
        cat = request.form.get('categoria')
        category = None
        if cat:
            category = Category.query.filter_by(nome=cat).first()
            if not category:
                category = Category(nome=cat)
                db.session.add(category)
                db.session.commit()
        p = Product(nome=nome, preco=preco, descricao=descricao, estoque=estoque, category=category)
        db.session.add(p)
        db.session.commit()
        return redirect(url_for('admin.admin_index'))
    cats = Category.query.all()
    return render_template('admin/new_product.html', categorias=cats)
