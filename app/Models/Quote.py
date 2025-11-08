from datetime import datetime
from app.Models.Base import *
from app.Models.Author import Author

class Quote(Base):
    id = AutoField(primary_key=True)
    author = ForeignKeyField(Author, backref='quotes', on_delete='CASCADE')
    text = TextField()
    category = CharField(max_length=50)
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'quote'

if __name__ == "__main__":
    db = connect_db()
    db.connect()
    db.create_tables([Quote])