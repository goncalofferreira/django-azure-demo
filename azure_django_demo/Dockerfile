FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 80
CMD ["gunicorn", "azure_django_demo.wsgi:application", "--bind", "0.0.0.0:80"]