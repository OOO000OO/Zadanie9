from app.Models.Author import Author


class AuthorController:
    @classmethod
    def get_all(cls):
        """Получить всех авторов"""
        return Author.select()

    @classmethod
    def get_by_id(cls, author_id):
        """Получить автора по ID"""
        try:
            return Author.get_by_id(author_id)
        except Author.DoesNotExist:
            return None

    @classmethod
    def add(cls, name, profession=None, bio=None):
        """Добавить нового автора"""
        # Проверяем, что имя не пустое
        if not name or not name.strip():
            return "Имя автора не может быть пустым"

        # Проверяем, нет ли уже автора с таким именем
        existing_author = Author.select().where(Author.name == name.strip()).first()
        if existing_author:
            return "Автор с таким именем уже существует"

        return Author.create(
            name=name.strip(),
            profession=profession.strip() if profession else None,
            bio=bio.strip() if bio else None
        )