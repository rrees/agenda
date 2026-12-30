import flask

from app.repositories import agenda


def front_page():
    return flask.render_template("index.html")

def upcoming():
    agenda_items = agenda.upcoming()
    return flask.render_template("upcoming.html", agenda_items=agenda_items)

def all():
    pass