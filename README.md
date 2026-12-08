# Django Student & College Management System

A full-stack Django and Django REST Framework project connecting student records (`student_db`) with college directory data (`college_db`) across MySQL databases.

## Project Structure
- **`p1/` (Student Management System):** CRUD web interface, cross-database college mapping via college `code`, student counts per college, college/course filtering, and REST APIs with Swagger documentation.
- **`p2/` (College Directory):** Manages college records (`name`, `code`, `location`) stored in MySQL.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework (DRF)
- **Database:** MySQL (`mysqlclient`)
- **API Docs:** Swagger / OpenAPI
- **Frontend:** HTML, CSS, Django Templates

## Setup & Run
1. Install dependencies: `pip install django djangorestframework mysqlclient drf-spectacular`
2. Configure MySQL credentials in `settings.py` (`student_db` and `college_db`).
3. Run the server:
   - Student app: `python manage.py runserver 8000`
   - College app: `python manage.py runserver 8001`
