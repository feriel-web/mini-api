# Image de base : Python 3.12 version légère
FROM python:3.12-slim

# Dossier de travail dans le conteneur
WORKDIR /code

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code de l'API
COPY app ./app

# Port utilisé par l'API
EXPOSE 8000

# Lancement de l'API avec uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]