
from app import app, db
from models.models import Category, Product, User
with app.app_context():
    db.create_all()
    if not Category.query.first():
        c1 = Category(nome='Cafés')
        c2 = Category(nome='Doces')
        db.session.add_all([c1,c2])
        db.session.commit()
    if not Product.query.first():
        p1 = Product(nome='Café Expresso', descricao='Expresso tradicional', preco=4.50, estoque=50, imagem_url='/static/img/placeholder.png', category_id=1)
        p2 = Product(nome='Brownie', descricao='Brownie de chocolate', preco=6.00, estoque=30, imagem_url='/static/img/placeholder.png', category_id=2)
        db.session.add_all([p1,p2])
        db.session.commit()
    print('DB criado e seed inserido.')
