@echo off
echo Running makemigrations...
python manage.py makemigrations

echo.
echo Running migrate...
python manage.py migrate

echo.
echo Starting Django development server...
echo.
echo URLs to open:
echo - http://127.0.0.1:8000/ (Student Form - Add CIE Marks)
echo - http://127.0.0.1:8000/low/ (View Students with CIE Less than 20)
echo.
python manage.py runserver
pause
