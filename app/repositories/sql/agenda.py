ALL = """SELECT *
FROM agenda
ORDER BY occurrence_date ASC, id ASC"""

UPCOMING = """SELECT *
FROM agenda
WHERE occurrence_date >= CURRENT_DATE
ORDER BY occurrence_date ASC, id ASC"""

GET_BY_EXTERNAL_ID = """SELECT *
FROM agenda
WHERE external_id = %(external_id)s"""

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

UPDATE = """UPDATE agenda
SET name = %(name)s,
    occurrence_date = %(occurrence_date)s,
    end_date = %(end_date)s,
    notes = %(notes)s
WHERE external_id = %(external_id)s"""
