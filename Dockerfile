
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY recipe_utils.py .
COPY test_recipe_utils.py .
COPY recipes.json .
COPY config.json .

CMD ["python", "app.py"]