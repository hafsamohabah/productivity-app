
# Productivity App API

## Description

Productivity App is a Flask REST API that allows users to register, log in, and manage their personal notes.

The application uses session-based authentication to protect user accounts and ensure that users can only access their own notes.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- SQLite
- Marshmallow
- Pipenv

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate into the project:

   cd productivity-app

3. Install dependencies:

   pipenv install

4. Activate the virtual environment:

   pipenv shell

5. Navigate into the server directory:

   cd server

6. Initialize migrations (first-time setup):

   flask db init

7. Create the database migration:

   flask db migrate -m "Initial migration"

8. Apply migrations:

   flask db upgrade

9. Seed the database:

   python seed.py

## Running the Application

From the server directory, run:

    python app.py

The API will run at:

    http://127.0.0.1:5555

## Authentication Endpoints

| Method | Endpoint | Description |
| POST | /signup | Register a new user |
| POST | /login | Log in |
| GET | /check_session | Check current session |
| DELETE | /logout | Log out |

## Notes Endpoints

| Method | Endpoint | Description |
| GET | /notes | Retrieve paginated notes |
| POST | /notes | Create a note |
| GET | /notes/<id> | Retrieve one note |
| PATCH | /notes/<id> | Update a note |
| DELETE | /notes/<id> | Delete a note |

## Pagination

The notes endpoint supports pagination.

Example:

    GET /notes?page=1&per_page=5

Default page size is 5 notes.

Maximum page size is 50 notes.

## Security

- Passwords are hashed using Flask-Bcrypt.
- Session-based authentication protects notes endpoints.
- Users can only access their own notes.
- Usernames must be unique.

## Demo Account

Username: demo

Password: demo12345

## Database Seeding

Run:

    python seed.py

This creates a demo user and three sample notes.

## License

This project was created as a student summative lab assignment.
