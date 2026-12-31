-- migrate:up

ALTER TABLE agenda
ADD COLUMN end_date DATE NULL;

-- migrate:down

ALTER TABLE agenda
DROP COLUMN IF EXISTS end_date;

