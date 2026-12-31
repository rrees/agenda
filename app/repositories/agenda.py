from .connection import connect
from . import sql


def add(name, occurrence_date, end_date=None):

    data = dict(name=name, occurrence_date=occurrence_date, end_date=end_date)

    with connect() as conn:
        with conn.cursor() as cursor:
            with conn.transaction():
                result = cursor.execute(sql.agenda.CREATE, data)
                return cursor.fetchone()["id"]


def upcoming(limit=None):
    with connect() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql.agenda.UPCOMING)
            return cursor.fetchall()