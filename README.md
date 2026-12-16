# Productivity App API

## Description

Productivity App is a Flask REST API that allows users to register, log in, and manage their personal notes.

The application uses session-based authentication to protect user accounts and ensure that users can only access their own notes.

Each note belongs to a specific user. Users can create, retrieve, update, and delete their own notes.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Bcrypt
- SQLite
- Pipenv

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hafsamohabah/productivity-app
```

### 2. Navigate into the project directory

```bash
cd productivity-app
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

### 5. Navigate into the server directory

```bash
cd server
```

### 6. Apply database migrations

The project already includes migration files. Apply them to create the database tables:

```bash
export FLASK_APP=app.py
flask db upgrade
```

### 7. Seed the database

```bash
python seed.py
```

This creates a demo user and three sample notes.

## Running the Application

From the `server` directory, run:

```bash
python app.py
```

The API will run at:

```text
http://127.0.0.1:5555
```

## Authentication Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/signup` | Register a new user |
| POST | `/login` | Log in |
| GET | `/check_session` | Check the current session |
| DELETE | `/logout` | Log out |

### Signup

**POST `/signup`**

Registers a new user.

Example request:

```json
{
  "username": "example_user",
  "password": "password123"
}
```

### Login

**POST `/login`**

Authenticates an existing user and creates a session.

Example request:

```json
{
  "username": "example_user",
  "password": "password123"
}
```

The session cookie returned by the login response must be included in subsequent requests to protected endpoints.

### Check Session

**GET `/check_session`**

Checks whether a user is currently authenticated.

### Logout

**DELETE `/logout`**

Clears the current user's session.

## Notes Endpoints

All notes endpoints require an authenticated session.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/notes` | Retrieve paginated notes belonging to the logged-in user |
| POST | `/notes` | Create a new note |
| GET | `/notes/<id>` | Retrieve a specific note |
| PATCH | `/notes/<id>` | Update a specific note |
| DELETE | `/notes/<id>` | Delete a specific note |

### Create a Note

**POST `/notes`**

Example request:

```json
{
  "title": "Study Plan",
  "content": "Complete my assignments and revise for exams."
}
```

### Update a Note

**PATCH `/notes/<id>`**

Updates the title or content of an existing note.

Example request:

```json
{
  "title": "Updated Study Plan"
}
```

## Pagination

The notes endpoint supports pagination using query parameters.

Example:

```text
GET /notes?page=1&per_page=5
```

- Default page number: 1
- Default page size: 5 notes
- Maximum page size: 50 notes

The response includes the notes and pagination information, such as the current page, total number of notes, and total pages.

## Security

- Passwords are hashed using Flask-Bcrypt before being stored in the database.
- Session-based authentication protects the notes endpoints.
- Users can only access, update, and delete their own notes.
- Usernames must be unique.
- Unauthenticated requests to protected endpoints are rejected.

## Demo Account

The following account is created when the database is seeded:

- **Username:** `demo`
- **Password:** `demo12345`

## Database Seeding

To populate the database with sample data, run this command from the `server` directory:

```bash
python seed.py
```

The seed script creates a demo user and three sample notes.

## License

This project was created as a student summative lab assignment.
