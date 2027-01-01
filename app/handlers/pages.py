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


def edit(external_id):
    item = agenda.get_by_external_id(external_id)
    if not item:
        flask.abort(404)

    form = AgendaItemForm(
        data={
            "name": item["name"],
            "occurrence_date": item["occurrence_date"],
            "end_date": item["end_date"],
            "notes": item["notes"],
        }
    )
    return flask.render_template("edit.html", form=form, item=item)