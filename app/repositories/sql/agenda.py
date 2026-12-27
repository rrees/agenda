ALL = """SELECT *
FROM agenda"""

UPCOMING = """SELECT *
FROM agenda
WHERE occurrance_date >= CURRENT_DATE"""

CREATE = """INSERT INTO agenda (
name,
occurrance_date
) VALUES (
	%(name)s,
	%(occurrance_date)s
)
RETURNING id"""
