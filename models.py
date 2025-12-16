from db import db

class Trend(db.Model):
    __tablename__ = "trends"

    id = db.Column(db.Integer, primary_key=True)
    topic = db.Column(db.String(255), nullable=False)
    platform = db.Column(db.String(50), nullable=False)
    score = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "topic": self.topic,
            "platform": self.platform,
            "score": self.score
        }
