from .connection import connect
from . import sql


def add(name, occurrence_date, end_date=None, notes=None):

    if not notes:
        notes = ""

    data = dict(
        name=name,
        occurrence_date=occurrence_date,
        end_date=end_date,
        notes=notes,
    )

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


def get_by_external_id(external_id):
    with connect() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql.agenda.GET_BY_EXTERNAL_ID, dict(external_id=external_id))
            return cursor.fetchone()


def update(external_id, name, occurrence_date, end_date=None, notes=None):
    if not notes:
        notes = ""

    data = dict(
        external_id=external_id,
        name=name,
        occurrence_date=occurrence_date,
        end_date=end_date,
        notes=notes,
    )

    with connect() as conn:
        with conn.cursor() as cursor:
            with conn.transaction():
                cursor.execute(sql.agenda.UPDATE, data)