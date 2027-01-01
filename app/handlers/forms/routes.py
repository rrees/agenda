from . import form_handlers

routes = [
    ("/agenda/forms/create", "add_agenda_item_form", form_handlers.add_agenda_item_form, ["POST"]),
    (
        "/agenda/<external_id>/forms/edit",
        "edit_agenda_item_form",
        form_handlers.edit_agenda_item_form,
        ["POST"],
    ),
]
