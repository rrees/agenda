from . import pages

routes = [
    ("/", "front_page", pages.front_page, ["GET"]),
    ("/upcoming", "upcoming", pages.upcoming, ["GET"]),
    ("/add", "add_agenda_item", pages.add, ["GET"]),
    ("/agenda/<external_id>/edit", "edit_agenda_item", pages.edit, ["GET"]),
]
