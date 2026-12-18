Django Contact Us – Docker & CI

A Django-based Contact Us web application containerized using Docker and Docker Compose, with MySQL as the database and GitHub Actions for Continuous Integration (CI).

🚀 Features
Django-based Contact Us application
Dockerfile for application containerization
Docker Compose for multi-container management
MySQL 8.4 database integration
Automatic database migrations
GitHub Actions CI workflow
Automated Django system checks
Automated test execution
🛠️ Tech Stack
Backend: Python, Django
Database: MySQL 8.4
Containerization: Docker
Orchestration: Docker Compose
CI: GitHub Actions
📁 Project Structure
text
django-contact-us-docker/
│
├── .github/
│   └── workflows/
│       └── contact-us.yml
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
├── manage.py
│
├── your_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── contact/
    ├── models.py
    ├── views.py
    ├── urls.py
    └── templates/

⚙️ Prerequisites

Make sure you have installed:

Python (if running locally)
Docker
Docker Compose
Git
🔧 Environment Configuration

Create a .env file in the project root:

env
MYSQL_ROOT_PASSWORD=rootpassword

DB_NAME=contactus_db
DB_USER=contactuser
DB_PASSWORD=yourpassword
DB_HOST=db
DB_PORT=3306


Update the values according to your configuration.

Important: Never commit your .env file or production credentials to GitHub.

🐳 Run with Docker Compose
1. Clone the repository
bash
git clone https://github.com/YOUR_USERNAME/django-contact-us-docker.git

2. Navigate to the project
bash
cd django-contact-us-docker

3. Build and start containers
bash
docker compose up -d --build

4. Access the application

Open your browser:

text
http://localhost:8000

5. Check running containers
bash
docker compose ps

6. View container logs
bash
docker compose logs -f

7. Stop containers
bash
docker compose down

🔄 GitHub Actions CI

This project uses GitHub Actions to automate testing whenever code is pushed to the main branch.

CI Pipeline Workflow
Checkout the repository.
Build the Docker image.
Start the MySQL database container.
Run Django database migrations.
Perform Django system checks.
Execute Django automated tests.
GitHub Actions Workflow

Workflow file:

.github/workflows/contact-us.yml

yaml
name: Django CI/CD

on:
  push:
    branches:
      - main

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Build Docker image
        run: docker compose build

      - name: Start database
        run: docker compose up -d db

      - name: Run migrations
        run: docker compose run --rm django-web python manage.py migrate

      - name: Django system check
        run: docker compose run --rm django-web python manage.py check

      - name: Run tests
        run: docker compose run --rm django-web python manage.py test

🧪 Run Django Tests Manually

To run tests inside Docker:

bash
docker compose run --rm django-web python manage.py test


To check the Django project:

bash
docker compose run --rm django-web python manage.py check

📌 What I Learned
Building Docker images using Dockerfile.
Managing multiple containers with Docker Compose.
Integrating Django with MySQL.
Automating database migrations.
Implementing Continuous Integration using GitHub Actions.
Running automated tests inside Docker containers.
👨‍💻 Author
Piyush kumar
https://github.com/piyushcodehubs
Your Name

GitHub: https://github.com/YOUR_USERNAME
