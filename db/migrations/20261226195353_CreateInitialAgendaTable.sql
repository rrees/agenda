-- migrate:up

CREATE TABLE IF NOT EXISTS agenda (
        id INT GENERATED ALWAYS AS IDENTITY,
        external_id uuid UNIQUE NOT NULL DEFAULT gen_random_uuid (),
        name text NOT NULL,
        occurrance_date DATE NOT NULL,
        notes text NULL,
        tags text[] NULL,
        created timestamp default current_timestamp,
        updated timestamp default current_timestamp
);

CREATE TRIGGER update_agenda_modtime
BEFORE UPDATE ON agenda
FOR EACH ROW EXECUTE PROCEDURE update_modified_column();

-- migrate:down


DROP TRIGGER IF EXISTS update_agenda_modtime ON agenda;

DROP TABLE IF EXISTS agenda;