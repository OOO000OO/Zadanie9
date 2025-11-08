from flask import Flask
from app.Routes.QuotesRoute import quote_bp
from app.Routes.AuthorsRoute import author_bp
from app.Models.Base import connect_db

app = Flask(__name__)

# Регистрируем blueprint
app.register_blueprint(quote_bp)
app.register_blueprint(author_bp)

@app.before_request
def before_request():
    # Открываем соединение с БД перед каждым запросом
    connect_db().connect()

@app.after_request
def after_request(response):
    # Закрываем соединение с БД после каждого запроса
    if not connect_db().is_closed():
        connect_db().close()
    return response

@app.route('/')
def hello():
    return "Платформа для цитат работает!"

if __name__ == "__main__":
    app.run(debug=True)