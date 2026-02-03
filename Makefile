.PHONY: install run test clean

install:
	pip install -r requirements.txt
	python -m playwright install chromium

run:
	python main.py

test:
	python check_env.py

server:
	python test_server.py

clean:
	find . -name "*.png" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true

update:
	pip install --upgrade -r requirements.txt
