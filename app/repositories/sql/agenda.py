ALL = """SELECT *
FROM agenda
ORDER BY occurrence_date ASC, id ASC"""

UPCOMING = """SELECT *
FROM agenda
WHERE occurrence_date >= CURRENT_DATE
ORDER BY occurrence_date ASC, id ASC"""

CREATE = """INSERT INTO agenda (
name,
occurrence_date,
end_date,
notes
) VALUES (
	%(name)s,
	%(occurrence_date)s,
	%(end_date)s,
	%(notes)s
)
RETURNING id"""
