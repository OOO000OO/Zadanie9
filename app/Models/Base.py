from peewee import *

def connect_db():
    mysql_db = MySQLDatabase(
        'YUrM1234_Zadanie',
        user='YUrM1234_Zadanie',
        password='123123',
        host='10.11.13.118',
        port=3306
    )
    return mysql_db

class Base(Model):
    class Meta:
        database = connect_db()

if __name__ == "__main__":
    connect_db().connect()