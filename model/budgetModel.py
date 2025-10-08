from database import database
from datetime import datetime

class Budget(database.Model):
    id= database.Column(database.Integer,primary_key=True)
    userId =database.Column(database.Integer,database.ForeignKey("user.id"))
    budget = database.Column(database.Integer,nullable = False)
    created_at = database.Column(database.DateTime,default= datetime.utcnow)
    updated_at = database.Column(database.DateTime,default= datetime.utcnow, onupdate= datetime.utcnow)