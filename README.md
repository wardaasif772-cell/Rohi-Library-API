# Rohi Library API

## Project Description
Rohi Library API is a REST API built using Django and Django REST Framework. It manages library books through CRUD operations.

## Technologies Used
- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Activate the virtual environment.
4. Install requirements:

   pip install -r requirements.txt

5. Run migrations:

   python manage.py migrate

6. Start the server:

   python manage.py runserver

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/books/ | List all books |
| POST | /api/books/ | Create a book |
| GET | /api/books/1/ | Get book details |
| PUT | /api/books/1/ | Update complete book |
| PATCH | /api/books/1/ | Update part of a book |
| DELETE | /api/books/1/ | Delete a book |
| GET | /api/books/?search=Peer | Search books |
| GET | /api/books/?available=true | Available books |
| GET | /api/books/stats/ | Library statistics |

## Testing
API requests are tested using Postman.