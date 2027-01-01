import flask

from app.repositories import agenda
from app.handlers.forms.form_models import AgendaItemForm


def front_page():
    agenda_items = agenda.upcoming(limit=10)
    return flask.render_template("index.html", agenda_items=agenda_items)


def upcoming():
    agenda_items = agenda.upcoming()
    return flask.render_template("upcoming.html", agenda_items=agenda_items)


def all():
    pass


def add():
    form = AgendaItemForm()
    return flask.render_template("add.html", form=form)