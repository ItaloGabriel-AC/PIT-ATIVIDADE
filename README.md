# Cafeteria Gourmet - Sistema Web (PIT-II)

Projeto acadêmico completo com front-end e back-end minimal funcional.

## Tecnologias
- Python (Flask)
- SQLite (para desenvolvimento; DDL MySQL incluso)
- HTML, CSS, JavaScript
- Padrão aproximado MVC

## Estrutura
- app.py - aplicação Flask
- models.py - modelos SQLAlchemy
- controllers/ - rotas organizadas (produto, admin)
- templates/ - templates Jinja2
- static/ - CSS, JS, imagens
- docs/ - documentação (Laudo, templates de teste, DDL .sql)

## Como rodar localmente
1. Criar e ativar venv:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate   # Windows
   ```
2. Instalar dependências:
   ```
   pip install -r requirements.txt
   ```
3. Inicializar banco de dados:
   ```
   python seed_db.py
   ```
4. Rodar:
   ```
   python app.py
   ```
Acesse http://127.0.0.1:5000

## Nota
O projeto usa SQLite para facilitar execução local. O arquivo `docs/ddl_mysql.sql` contém o DDL MySQL equivalente caso deseje migrar.
