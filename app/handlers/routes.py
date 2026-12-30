from . import pages

routes = [
    ("/", "front_page", pages.front_page, ["GET"]),
    ("/upcoming", "upcoming", pages.upcoming, ["GET"]),
]
