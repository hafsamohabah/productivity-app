
from flask import Flask, request, session
from flask_migrate import Migrate

from config import Config
from models import db, bcrypt, User, Note


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)

migrate = Migrate(app, db)


@app.route("/")
def home():
    return {"message": "Productivity App API is running!"}


# Find the currently logged-in user
def get_current_user():
    user_id = session.get("user_id")

    if not user_id:
        return None

    return db.session.get(User, user_id)


# -------------------------
# AUTHENTICATION
# -------------------------

# Register a new user
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True)

    if not data:
        return {"errors": ["Request data is required"]}, 400

    username = data.get("username")
    password = data.get("password")
    password_confirmation = data.get("password_confirmation")

    if not username or not password:
        return {"errors": ["Username and password are required"]}, 400

    if password != password_confirmation:
        return {"errors": ["Passwords do not match"]}, 422

    existing_user = User.query.filter_by(username=username).first()

    if existing_user:
        return {"errors": ["Username already exists"]}, 409

    new_user = User(username=username)
    new_user.set_password(password)

    db.session.add(new_user)
    db.session.commit()

    session.clear()
    session["user_id"] = new_user.id

    return {
        "id": new_user.id,
        "username": new_user.username
    }, 201


# Log in an existing user
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not data:
        return {"errors": ["Request data is required"]}, 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return {"errors": ["Username and password are required"]}, 400

    user = User.query.filter_by(username=username).first()

    if not user or not user.check_password(password):
        return {"errors": ["Invalid username or password"]}, 401

    session.clear()
    session["user_id"] = user.id

    return {
        "id": user.id,
        "username": user.username
    }, 200


# Check the current session
@app.route("/check_session", methods=["GET"])
def check_session():
    user = get_current_user()

    if not user:
        session.clear()
        return {}, 401

    return {
        "id": user.id,
        "username": user.username
    }, 200


# Log out the current user
@app.route("/logout", methods=["DELETE"])
def logout():
    session.clear()

    return {}, 200


# -------------------------
# NOTES CRUD
# -------------------------

# View all notes with pagination
@app.route("/notes", methods=["GET"])
def get_notes():
    user = get_current_user()

    if not user:
        return {"error": "Unauthorized"}, 401

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    if page < 1 or per_page < 1 or per_page > 50:
        return {"error": "Invalid pagination values"}, 400

    notes = Note.query.filter_by(user_id=user.id).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return {
        "notes": [
            {
                "id": note.id,
                "title": note.title,
                "content": note.content,
                "user_id": note.user_id
            }
            for note in notes.items
        ],
        "pagination": {
            "page": notes.page,
            "per_page": notes.per_page,
            "total_pages": notes.pages,
            "total_notes": notes.total
        }
    }, 200


# Create a note
@app.route("/notes", methods=["POST"])
def create_note():
    user = get_current_user()

    if not user:
        return {"error": "Unauthorized"}, 401

    data = request.get_json(silent=True)

    if not data:
        return {"error": "Request data is required"}, 400

    title = data.get("title")
    content = data.get("content")

    if not title or not content:
        return {"error": "Title and content are required"}, 400

    new_note = Note(
        title=title,
        content=content,
        user_id=user.id
    )

    db.session.add(new_note)
    db.session.commit()

    return {
        "message": "Note created successfully",
        "note": {
            "id": new_note.id,
            "title": new_note.title,
            "content": new_note.content,
            "user_id": new_note.user_id
        }
    }, 201


# View one note
@app.route("/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    user = get_current_user()

    if not user:
        return {"error": "Unauthorized"}, 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if not note:
        return {"error": "Note not found"}, 404

    return {
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "user_id": note.user_id
    }, 200


# Update a note
@app.route("/notes/<int:note_id>", methods=["PATCH"])
def update_note(note_id):
    user = get_current_user()

    if not user:
        return {"error": "Unauthorized"}, 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if not note:
        return {"error": "Note not found"}, 404

    data = request.get_json(silent=True)

    if not data:
        return {"error": "Request data is required"}, 400

    if "title" in data:
        if not data["title"]:
            return {"error": "Title cannot be empty"}, 400
        note.title = data["title"]

    if "content" in data:
        if not data["content"]:
            return {"error": "Content cannot be empty"}, 400
        note.content = data["content"]

    db.session.commit()

    return {
        "message": "Note updated successfully",
        "note": {
            "id": note.id,
            "title": note.title,
            "content": note.content,
            "user_id": note.user_id
        }
    }, 200


# Delete a note
@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    user = get_current_user()

    if not user:
        return {"error": "Unauthorized"}, 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if not note:
        return {"error": "Note not found"}, 404

    db.session.delete(note)
    db.session.commit()

    return {"message": "Note deleted successfully"}, 200


if __name__ == "__main__":
    app.run(port=5555, debug=True)
