PYTHON ?= python

install:
	$(PYTHON) -m pip install -r requirements.txt

generate-data:
	$(PYTHON) -m src.data_generation.generate_enterprise_data

generate-requests:
	$(PYTHON) -m src.data_generation.generate_ai_requests

run-pipeline:
	$(PYTHON) -m src.pipeline.run_all

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m ruff check .

format:
	$(PYTHON) -m ruff format .

dashboard:
	streamlit run src/dashboard/app.py

api:
	uvicorn src.api.main:app --reload

docker-up:
	docker compose up --build

docker-down:
	docker compose down
