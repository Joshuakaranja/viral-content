from app import create_app
from db import db
from models import Trend

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    trends = [
        Trend(topic="#NairobiNights", platform="Twitter", score=87),
        Trend(topic="#AIinAfrica", platform="LinkedIn", score=92),
        Trend(topic="#RemoteWorkKE", platform="Instagram", score=76),
    ]

    db.session.add_all(trends)
    db.session.commit()

    print("Database seeded")
