from .connection import connect
from . import sql


def add(name, occurrance_date):

    data = dict(name=name, occurrance_date=occurrance_date)

    with connect() as conn:
        with conn.cursor() as cursor:
            with conn.transaction():
                result = cursor.execute(sql.agenda.CREATE, data)
                return cursor.fetchone()["id"]
