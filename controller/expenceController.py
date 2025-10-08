from flask import jsonify,request
from database import database
from flask_jwt_extended import jwt_required, get_jwt_identity
from model.expenceModel import Expence
from model.budgetModel import Budget
class expenceController:

    @jwt_required()
    def addBudget(self):
       data = request.get_json()
       if not  data:
          return{"error":"Not found"},404
       current_user_id = int(get_jwt_identity())  
       budget=Budget(
          userId = current_user_id,
          budget = data.get("budget")
       )
       database.session.add(budget)
       database.session.commit()
       return{"message":"Budget added",
              "id":budget.id,
              "budget":budget.budget},200
    
    @jwt_required()
    def getBudget(self,id):
     budget = Budget.query.get(id)
     if not budget:
        return{"error":"Not found"},404
     
     return jsonify (
     {
        "id": budget.id,
        "budget":budget.budget,
        "userId":budget.userId
     }),200
    


    @jwt_required()
    def createExpence(self):
        data = request.get_json()
        if not data:
            return {"error": "not found"}, 404

        current_user_id = int(get_jwt_identity())  
    
        newexpence = Expence(
        amount=float(data.get("amount")),              
        expenceType=str(data.get("expenceType")),
        is_saving =bool(data.get("is_saving")),      
        userId=current_user_id
            )

        database.session.add(newexpence)
        database.session.commit()

        return {
            "message": "Expence added",
            "id": newexpence.id,
            "amount": newexpence.amount,
            "expenceType": newexpence.expenceType
        }, 201
 
       
    
    def getExpence(self,userId):
        data = Expence.query.filter_by(userId=userId).all()
        if not data:
         return{"error":"data not found"}
        result=[]
        for d in data:
         result.append({
        "id":d.id,
        "amount":d.amount,
        "expenceType":d.expenceType,
        "userId":d.userId,
        "is_saving":d.is_saving,
        "created_at":d.created_at,
        "updated_at":d.updated_at
        })
        return jsonify(result)
  
    @jwt_required()
    def deleteExpence(self,id):
        data = Expence.query.get(id)
        if not data:
         return{"error":"Not found"},200
        
        database.session.delete(data)
        database.session.commit()
        return{"message":"Expence Deleted"},200
  
    @jwt_required()
    def updateExpence(self,id):
        data  = request.json
        expence = Expence.query.get(id)
        if not data:
         return{"error":"not found"},404
        
        expence.amount=data.get("amount",expence.amount)
        expence.expenceType=data.get("expenceType",expence.expenceType)
        database.session.commit()
        return{"message":"updated"},200