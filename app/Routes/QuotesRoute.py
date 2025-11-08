from flask import Blueprint, jsonify, request

quote_bp = Blueprint('quotes', __name__, url_prefix='/quotes')


@quote_bp.route('/', methods=['GET'])
def get_quotes():
    """
    GET /quotes - Получить все цитаты
    """
    try:
        from app.Controllers.QuoteController import QuoteController
        quotes = QuoteController.get_all()

        quotes_list = []
        for quote in quotes:
            quotes_list.append({
                'id': quote.id,
                'text': quote.text,
                'category': quote.category,
                'author': {
                    'id': quote.author.id,
                    'name': quote.author.name,
                    'profession': quote.author.profession
                },
                'created_at': quote.created_at.isoformat() if quote.created_at else None,
                'updated_at': quote.updated_at.isoformat() if quote.updated_at else None
            })

        return jsonify({
            "success": True,
            "quotes": quotes_list,
            "count": len(quotes_list)
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при получении цитат: {str(error)}"
        }), 500


@quote_bp.route('/', methods=['POST'])
def create_quote():
    """
    POST /quotes - Добавить новую цитату
    """
    try:
        from app.Controllers.QuoteController import QuoteController

        data = request.get_json()
        if data is None:
            return jsonify({
                "success": False,
                "error": "Нет данных"
            }), 422

        # Проверяем обязательные поля
        required_fields = ['author_id', 'text', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    "success": False,
                    "error": f"Отсутствует обязательное поле: {field}"
                }), 422

        new_quote = QuoteController.add(
            author_id=data['author_id'],
            text=data['text'],
            category=data['category']
        )

        # Проверяем, вернулась ли цитата или ошибка
        if isinstance(new_quote, str):
            return jsonify({
                "success": False,
                "error": new_quote
            }), 422

        return jsonify({
            "success": True,
            "message": "Цитата создана",
            "quote": {
                'id': new_quote.id,
                'text': new_quote.text,
                'category': new_quote.category,
                'author_id': new_quote.author.id,
                'created_at': new_quote.created_at.isoformat() if new_quote.created_at else None,
                'updated_at': new_quote.updated_at.isoformat() if new_quote.updated_at else None
            }
        }), 201

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при создании цитаты: {str(error)}"
        }), 500


@quote_bp.route('/random', methods=['GET'])
def get_random_quote():
    """
    GET /quotes/random - Получить случайную цитату
    """
    try:
        from app.Controllers.QuoteController import QuoteController

        random_quote = QuoteController.get_random()

        if not random_quote:
            return jsonify({
                "success": False,
                "error": "Цитаты не найдены"
            }), 404

        return jsonify({
            "success": True,
            "quote": {
                'id': random_quote.id,
                'text': random_quote.text,
                'category': random_quote.category,
                'author': {
                    'id': random_quote.author.id,
                    'name': random_quote.author.name,
                    'profession': random_quote.author.profession
                },
                'created_at': random_quote.created_at.isoformat() if random_quote.created_at else None,
                'updated_at': random_quote.updated_at.isoformat() if random_quote.updated_at else None
            }
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при получении случайной цитаты: {str(error)}"
        }), 500


@quote_bp.route('/category/<string:category>', methods=['GET'])
def get_quotes_by_category(category):
    """
    GET /quotes/category/<category> - Получить цитаты по категории
    """
    try:
        from app.Controllers.QuoteController import QuoteController

        quotes = QuoteController.get_by_category(category)

        quotes_list = []
        for quote in quotes:
            quotes_list.append({
                'id': quote.id,
                'text': quote.text,
                'category': quote.category,
                'author': {
                    'id': quote.author.id,
                    'name': quote.author.name,
                    'profession': quote.author.profession
                },
                'created_at': quote.created_at.isoformat() if quote.created_at else None,
                'updated_at': quote.updated_at.isoformat() if quote.updated_at else None
            })

        return jsonify({
            "success": True,
            "quotes": quotes_list,
            "count": len(quotes_list),
            "category": category
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при получении цитат по категории: {str(error)}"
        }), 500


@quote_bp.route('/<int:quote_id>', methods=['DELETE'])
def delete_quote(quote_id):
    """
    DELETE /quotes/<id> - Удалить цитату
    """
    try:
        from app.Controllers.QuoteController import QuoteController

        result = QuoteController.delete(quote_id)

        if isinstance(result, str):
            return jsonify({
                "success": False,
                "error": result
            }), 422

        return jsonify({
            "success": True,
            "message": "Цитата удалена"
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при удалении цитаты: {str(error)}"
        }), 500