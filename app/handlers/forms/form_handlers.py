import flask

from app.repositories import agenda

from .form_models import AgendaItemForm


def add_agenda_item_form():
    form = AgendaItemForm(flask.request.form)
    if not form.validate():
        return flask.render_template("add.html", form=form), 400

    agenda.add(
        name=form.name.data,
        occurrence_date=form.occurrence_date.data,
        end_date=form.end_date.data,
        notes=form.notes.data,
    )
    return flask.redirect(flask.url_for("upcoming"))


def edit_agenda_item_form(external_id):
    item = agenda.get_by_external_id(external_id)
    if not item:
        flask.abort(404)

    form = AgendaItemForm(flask.request.form)
    if not form.validate():
        return flask.render_template("edit.html", form=form, item=item), 400

    agenda.update(
        external_id=external_id,
        name=form.name.data,
        occurrence_date=form.occurrence_date.data,
        end_date=form.end_date.data,
        notes=form.notes.data,
    )
    return flask.redirect(flask.url_for("upcoming"))