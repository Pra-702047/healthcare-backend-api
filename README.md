@"
# Healthcare Backend API

A REST API built using Django REST Framework and PostgreSQL to manage patients, doctors, and patient-doctor mappings.

## Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication
- SimpleJWT

## Features

- User registration and login
- JWT-based authentication
- Patient CRUD operations
- Doctor CRUD operations
- Patient-doctor mapping
- Duplicate mapping prevention
- User-specific data access
- Input validation

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file and configure database credentials.
5. Run migrations:

   python manage.py migrate

6. Start the server:

   python manage.py runserver

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register/ | Register user |
| POST | /api/auth/login/ | Login |
| POST | /api/auth/refresh/ | Refresh token |
| GET, POST | /api/patients/ | List/Create patients |
| GET, PUT, PATCH, DELETE | /api/patients/<id>/ | Patient details |
| GET, POST | /api/doctors/ | List/Create doctors |
| GET, PUT, PATCH, DELETE | /api/doctors/<id>/ | Doctor details |
| GET, POST | /api/mappings/ | List/Create mappings |
| GET | /api/mappings/<id>/ | Get mappings by patient ID |
| DELETE | /api/mappings/<id>/ | Delete mapping by mapping ID |

## Authentication

Protected endpoints require a JWT access token.

Authorization: Bearer <access_token>
"@ | Set-Content README.md