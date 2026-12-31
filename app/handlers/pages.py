import flask

from app.repositories import agenda


def front_page():
    agenda_items = agenda.upcoming(limit=10)
    return flask.render_template("index.html", agenda_items=agenda_items)

def upcoming():
    agenda_items = agenda.upcoming()
    return flask.render_template("upcoming.html", agenda_items=agenda_items)

def all():
    pass