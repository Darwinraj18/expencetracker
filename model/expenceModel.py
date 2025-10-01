from database import database

from datetime import datetime

class Expence(database.Model):
    id = database.Column(database.Integer,primary_key=True)
    amount = database.Column(database.Integer,nullable=False)
    expenceType = database.Column(database.String(200),nullable=False)
    userId =database.Column(database.Integer,database.ForeignKey("user.id"))
    is_saving = database.Column(database.Boolean, default=False)
    created_at = database.Column(database.DateTime,default=datetime.utcnow)
    updated_at = database.Column(database.DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)