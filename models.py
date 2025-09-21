from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class TestPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    start_hz = db.Column(db.Float)
    stop_hz = db.Column(db.Float)
    step_hz = db.Column(db.Float)
    gain_min = db.Column(db.Float)
    gain_max = db.Column(db.Float)
    rl_max = db.Column(db.Float)  # return loss threshold
