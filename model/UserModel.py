from database import database
from datetime import datetime

class User(database.Model):
    id = database.Column(database.Integer,primary_key= True)
    name = database.Column(database.String(200),nullable=False)
    email =database.Column(database.String(200),nullable=False)
    password =database.Column(database.String(200),nullable=False)
    phone=database.Column(database.Integer,nullable=False)
    created_at =database.Column(database.DateTime,default=datetime.utcnow)
    updated_at = database.Column(database.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    expence = database.relationship("Expence", backref="author", lazy=True)
    budget = database.relationship("Budget",backref="author",lazy= True)