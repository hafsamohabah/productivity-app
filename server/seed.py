
from app import app
from models import db, User, Note


with app.app_context():

    # Create a demo user
    user = User.query.filter_by(username="demo").first()

    if not user:
        user = User(username="demo")
        user.set_password("demo12345")

        db.session.add(user)
        db.session.commit()

    # Create sample notes
    if not Note.query.filter_by(user_id=user.id).first():

        note1 = Note(
            title="Study Plan",
            content="Complete my Python and Flask assignments.",
            user_id=user.id
        )

        note2 = Note(
            title="Daily Tasks",
            content="Review notes and complete pending tasks.",
            user_id=user.id
        )

        note3 = Note(
            title="Project Ideas",
            content="Develop a personal productivity application.",
            user_id=user.id
        )

        db.session.add_all([note1, note2, note3])
        db.session.commit()

    print("Database seeded successfully!")
