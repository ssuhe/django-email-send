## create and start project
```
python3 -m venv venv
source venv/bin/activate
pip install django
django-admin startproject config .
python manage.py migrate
python mangage.py runserver
```

## create admin user
```
python manage.py createsuperuser
```

## create application
```
python manage.py startapp email
```