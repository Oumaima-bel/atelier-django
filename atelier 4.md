# Déploiement d’une application Django avec Docker, MySQL et Dokploy

## Module
Développement Web avec Django

## Année universitaire
2025 – 2026

---

#  Présentation du projet

Ce projet consiste à déployer une application Django connectée à une base de données MySQL en utilisant :

- Docker
- Docker Compose
- Docker Hub
- Dokploy

L’objectif principal est de conteneuriser l’application puis de la déployer sur une machine virtuelle Cloud.

---

#  Technologies utilisées

- Python
- Django
- MySQL
- Docker
- Docker Compose
- Docker Hub
- Dokploy
- Gunicorn
- WhiteNoise

---

#  Structure du projet

```bash
mon-projet-django/
│
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env
├── .dockerignore
├── entrypoint.sh
│
├── ecommerce/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/
│   ├── models.py
│   ├── views.py
|   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
|
├── products/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│
├── media/
├── static/
└── staticfiles/
````


#  Configuration du fichier `.env`

```env
DJANGO_SECRET_KEY=change-this-secret-key
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=*

MYSQL_ROOT_PASSWORD=root
MYSQL_DATABASE=DB_ECOMMERCE
MYSQL_USER=django
MYSQL_PASSWORD=django
MYSQL_HOST=db
MYSQL_PORT=3306
```

---

#  Fichier `requirements.txt`

```txt
Django>=5.2,<6.0
mysqlclient
gunicorn
whitenoise
Pillow
```

---

#  Dockerfile

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
gcc \
default-libmysqlclient-dev \
pkg-config \
&& rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

COPY entrypoint.sh /entrypoint.sh

RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

CMD ["gunicorn", "ecommerce.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "1", "--timeout", "120"]
```

---

#  Fichier `entrypoint.sh`

```bash
#!/bin/sh

echo "Application Django : démarrage..."

echo "Application des migrations..."
python manage.py migrate --noinput

echo "Collecte des fichiers statiques..."
python manage.py collectstatic --noinput

echo "Lancement du serveur..."
exec "$@"
```

---

#  Fichier `.dockerignore`

```txt
__pycache__
*.pyc
*.pyo
*.pyd
.env
.git
.gitignore
db.sqlite3
venv
.venv
node_modules
staticfiles
```

---

#  Docker Compose

```yaml
services:

  db:
    image: mysql:8.0

    restart: unless-stopped

    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: ${MYSQL_DATABASE}
      MYSQL_USER: ${MYSQL_USER}
      MYSQL_PASSWORD: ${MYSQL_PASSWORD}

    volumes:
      - db_data:/var/lib/mysql

    healthcheck:
      test: ["CMD-SHELL", "mysqladmin ping -h localhost -u root -p$${MYSQL_ROOT_PASSWORD} || exit 1"]
      interval: 10s
      timeout: 5s
      retries: 10

  web:
    build: .

    restart: unless-stopped

    env_file:
      - .env

    ports:
      - "8000:8000"

    depends_on:
      db:
        condition: service_healthy

volumes:
  db_data:
```

---

#  Construction et lancement des conteneurs

## Construire et lancer les conteneurs

```bash
docker compose up -d --build
```

## Vérifier les conteneurs

```bash
docker compose ps
```

## Afficher les logs

```bash
docker compose logs -f web
```

```bash
docker compose logs -f db
```

---

#  Test de l’application

Ouvrir :

```txt
http://localhost:8000/products/
```

<img width="1918" height="961" alt="image" src="https://github.com/user-attachments/assets/3763201c-1615-406b-9caf-5c798407e4ec" />

---

#  Création du super utilisateur

```bash
docker compose exec web python manage.py createsuperuser
```

Accéder ensuite à :

```txt
http://localhost:8000/admin/
```


<img width="1918" height="952" alt="image" src="https://github.com/user-attachments/assets/6314c35f-56b9-461b-85f8-092854b62094" />

---

#  Vérification de MySQL

Entrer dans MySQL :

```bash
docker compose exec db mysql -u django -p DB_ECOMMERCE
```

Afficher les tables :

```sql
SHOW TABLES;
```

<img width="386" height="428" alt="image" src="https://github.com/user-attachments/assets/30100dbb-d0e0-4410-a980-81e3f679bc96" />


Afficher les produits :

```sql
SELECT * FROM products_product;
```
<img width="1557" height="265" alt="image" src="https://github.com/user-attachments/assets/c6b67f0d-68d2-434b-b420-6996cf3eb739" />

---

#  Construction de l’image Docker

```bash
docker build -t username/mon-projet-django:v1 .
```

Exemple :

```bash
docker build -t oumaimabel204/django_ecommerce:v1 .
```

<img width="1918" height="1015" alt="image" src="https://github.com/user-attachments/assets/c03e01f3-9b75-4cb7-b4a2-ee894865801e" />


---

#  Publication sur Docker Hub

Connexion :

```bash
docker login
```

Publication :

```bash
docker push oumaimabel204/django_ecommerce:v1
```

<img width="1918" height="922" alt="image" src="https://github.com/user-attachments/assets/04ccaeff-7ba3-42e0-8a8a-dc0eb621002b" />



---


#  Déploiement avec Dokploy

## Connexion à Dokploy

Ouvrir :

```txt
http://IP_VM:3000
```

<img width="1918" height="901" alt="image" src="https://github.com/user-attachments/assets/84b6407d-fde6-46ed-8f00-f676abf2ad03" />


---



#  Création du projet Dokploy

Créer un projet :

```txt
projet-etudiant
```
<img width="1918" height="702" alt="image" src="https://github.com/user-attachments/assets/6ad75fd3-b1e9-4fce-8876-c504988c5adf" />

---


#  Service Docker Compose sur Dokploy

Créer un service :

```txt
Create Service -> Docker Compose
```

Coller le fichier `docker-compose.yml`.

<img width="1918" height="908" alt="image" src="https://github.com/user-attachments/assets/62c963d9-4254-422b-bb01-e7ced30f8cda" />


---



#  Variables d’environnement Dokploy

Ajouter :

```env
DJANGO_SECRET_KEY=change-this-secret-key
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=*

MYSQL_ROOT_PASSWORD=root
MYSQL_DATABASE=DB_ECOMMERCE
MYSQL_USER=django
MYSQL_PASSWORD=django
MYSQL_HOST=db
MYSQL_PORT=3306
```

<img width="1918" height="912" alt="image" src="https://github.com/user-attachments/assets/3f3e6db5-2ee2-4993-92ce-37344f1b709e" />

---

#  Application déployée sur le Cloud

<img width="1918" height="963" alt="image" src="https://github.com/user-attachments/assets/8d1ec007-9aa1-4d04-8fe9-5019a1abd61c" />

---

#  Auteur

* Nom : oumaima belhaddad

