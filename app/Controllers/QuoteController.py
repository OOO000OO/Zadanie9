from app.Models.Quote import Quote
from app.Models.Author import Author
import random


class QuoteController:
    @classmethod
    def get_all(cls):
        """Получить все цитаты"""
        return Quote.select()

    @classmethod
    def get_by_id(cls, quote_id):
        """Получить цитату по ID"""
        try:
            return Quote.get_by_id(quote_id)
        except Quote.DoesNotExist:
            return None

    @classmethod
    def get_random(cls):
        """Получить случайную цитату"""
        try:
            # Получаем все цитаты
            all_quotes = list(Quote.select())

            # Если нет цитат, возвращаем None
            if not all_quotes:
                return None

            # Выбираем случайную цитату
            return random.choice(all_quotes)
        except Exception:
            return None

    @classmethod
    def get_by_author(cls, author_id):
        """Получить цитаты по автору"""
        return Quote.select().where(Quote.author == author_id)

    @classmethod
    def get_by_category(cls, category):
        """Получить цитаты по категории"""
        return Quote.select().where(Quote.category == category)

    @classmethod
    def add(cls, author_id, text, category):
        """Добавить новую цитату"""
        # Проверяем существование автора
        try:
            author = Author.get_by_id(author_id)
        except Author.DoesNotExist:
            return "Автор не найден"

        # Проверяем, что текст не пустой
        if not text or not text.strip():
            return "Текст цитаты не может быть пустым"

        # Проверяем, что категория не пустая
        if not category or not category.strip():
            return "Категория не может быть пустой"

        return Quote.create(
            author=author_id,
            text=text.strip(),
            category=category.strip()
        )

    @classmethod
    def delete(cls, quote_id):
        """Удалить цитату"""
        try:
            quote = Quote.get_by_id(quote_id)
            quote.delete_instance()
            return True
        except Quote.DoesNotExist:
            return "Цитата не найдена"