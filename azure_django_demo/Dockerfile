# ------------------------------
# Imagem base Python slim
# ------------------------------
FROM python:3.11-slim

# ------------------------------
# Diretório de trabalho no container
# ------------------------------
WORKDIR /app

# ------------------------------
# Copiar requirements e instalar dependências
# ------------------------------
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ------------------------------
# Copiar todo o projeto para o container
# ------------------------------
COPY . .

# ------------------------------
# Expor a porta usada pelo Gunicorn
# ------------------------------
EXPOSE 80

# ------------------------------
# Comando de inicialização Gunicorn otimizado
# ------------------------------
CMD ["gunicorn", \
     "--env", "DJANGO_SETTINGS_MODULE=azure_django_demo.settings", \
     "azure_django_demo.wsgi:application", \
     "--workers", "3", \
     "--threads", "2", \
     "--timeout", "120", \ 
     "--bind", "0.0.0.0:80",\
     #"--log-level", "info", \
     #"--access-logfile", "-", \
     "--error-logfile", "-"]
