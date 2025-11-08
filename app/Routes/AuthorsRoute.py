from flask import Blueprint, jsonify, request

author_bp = Blueprint('authors', __name__, url_prefix='/authors')


@author_bp.route('/', methods=['GET'])
def get_authors():
    """
    GET /authors - Получить всех авторов
    """
    try:
        from app.Controllers.AuthorController import AuthorController

        authors = AuthorController.get_all()

        authors_list = []
        for author in authors:
            authors_list.append({
                'id': author.id,
                'name': author.name,
                'profession': author.profession,
                'bio': author.bio,
                'created_at': author.created_at.isoformat() if author.created_at else None,
                'updated_at': author.updated_at.isoformat() if author.updated_at else None
            })

        return jsonify({
            "success": True,
            "authors": authors_list,
            "count": len(authors_list)
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при получении авторов: {str(error)}"
        }), 500


@author_bp.route('/', methods=['POST'])
def create_author():
    """
    POST /authors - Добавить нового автора
    """
    try:
        from app.Controllers.AuthorController import AuthorController

        data = request.get_json()
        if data is None:
            return jsonify({
                "success": False,
                "error": "Нет данных"
            }), 422

        # Проверяем обязательные поля
        if 'name' not in data:
            return jsonify({
                "success": False,
                "error": "Отсутствует обязательное поле: name"
            }), 422

        new_author = AuthorController.add(
            name=data['name'],
            profession=data.get('profession'),
            bio=data.get('bio')
        )

        # Проверяем, вернулся ли автор или ошибка
        if isinstance(new_author, str):
            return jsonify({
                "success": False,
                "error": new_author
            }), 422

        return jsonify({
            "success": True,
            "message": "Автор создан",
            "author": {
                'id': new_author.id,
                'name': new_author.name,
                'profession': new_author.profession,
                'bio': new_author.bio,
                'created_at': new_author.created_at.isoformat() if new_author.created_at else None,
                'updated_at': new_author.updated_at.isoformat() if new_author.updated_at else None
            }
        }), 201

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при создании автора: {str(error)}"
        }), 500


@author_bp.route('/<int:author_id>/quotes', methods=['GET'])
def get_author_quotes(author_id):
    """
    GET /authors/<id>/quotes - Получить все цитаты автора
    """
    try:
        from app.Controllers.QuoteController import QuoteController

        quotes = QuoteController.get_by_author(author_id)

        quotes_list = []
        for quote in quotes:
            quotes_list.append({
                'id': quote.id,
                'text': quote.text,
                'category': quote.category,
                'created_at': quote.created_at.isoformat() if quote.created_at else None,
                'updated_at': quote.updated_at.isoformat() if quote.updated_at else None
            })

        return jsonify({
            "success": True,
            "quotes": quotes_list,
            "count": len(quotes_list),
            "author_id": author_id
        }), 200

    except Exception as error:
        return jsonify({
            "success": False,
            "error": f"Ошибка при получении цитат автора: {str(error)}"
        }), 500