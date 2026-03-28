# Django MVC Application with Docker and Kubernetes

## Project Overview
This project is a simple web application developed using the Django framework. The application follows the MVC pattern (Model, View, Template) and displays messages stored in a database.

The main goal of this project is to demonstrate how to:
- Learn a new framework (Django)
- Build a basic MVC application
- Containerize the application using Docker
- Deploy the application using Kubernetes

---

## Technologies Used
- Python
- Django
- Docker
- Kubernetes

---

## Application Features
- Displays messages from the database
- Uses Django model, view, and template structure
- Simple and easy-to-understand UI

---

## Project Structure

mysite/
│
├── main/ # Django app
├── mysite/ # Project settings
├── templates/ # HTML templates
├── Dockerfile # Docker configuration
├── requirements.txt # Python dependencies
└── k8s/ # Kubernetes YAML files


---

## Setup Instructions

### 1. Clone the repository

git clone <your-repo-link>
cd mysite


### 2. Create virtual environment

python -m venv venv
source venv/Scripts/activate


### 3. Install dependencies

pip install -r requirements.txt


### 4. Run the application

python manage.py runserver


Open:

http://127.0.0.1:8000/


---

## Docker Setup

### Build Docker image

docker build -t django-mvc-app:v1 .


### Run container

docker run -p 8000:8000 django-mvc-app:v1


Open:

http://localhost:8000/


---

## Kubernetes Deployment

### Apply deployment

kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml


### Check resources

kubectl get pods
kubectl get services


### Access application

http://localhost:30080/


---

## Screenshots
(Add your screenshots here if needed)

---

## Author
Arulrajah

---

## Notes
This is a simple project created for academic purposes to demonstrate MVC architecture and cloud-native deployment using Docker and Kubernetes.