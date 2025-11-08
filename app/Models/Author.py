from datetime import datetime
from app.Models.Base import *

class Author(Base):
    id = AutoField(primary_key=True)
    name = CharField(max_length=100)
    profession = CharField(max_length=100, null=True)
    bio = TextField(null=True)
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'author'

if __name__ == "__main__":
    db = connect_db()
    db.connect()
    db.create_tables([Author])