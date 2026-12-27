
serve:
	pipenv run python runserver.py

migrate:
	dbmate up

create-migration migration_name:
	dbmate new {{migration_name}}

deploy:
	flyctl deploy

format:
	ruff format app