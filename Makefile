run:
	uvicorn main:app --reload --port 9000

install:
	pip install -r requirements.txt

test:
	pytest -v

format:
	black .

lint:
	flake8 .
