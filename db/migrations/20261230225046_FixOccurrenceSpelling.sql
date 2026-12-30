-- migrate:up

ALTER TABLE agenda
RENAME COLUMN occurrance_date TO occurrence_date;

-- migrate:down

ALTER TABLE agenda
RENAME COLUMN occurrence_date TO occurrance_date;
