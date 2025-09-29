from flask import jsonify,request
from model.UserModel import User
from database import database
from  werkzeug.security import generate_password_hash
from flask_jwt_extended import create_access_token, create_refresh_token
from werkzeug.security import check_password_hash
class userController:

 def userRegistration(self):
    data = request.get_json()
    if not data:
        return {"error": "data not found"}, 400

    email = data.get('email')
    password = data.get('password')

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"msg": "User already exists"}), 400

    hashed_password = generate_password_hash(password)

    user = User(
        name=data.get("name"),
        phone=data.get("phone"),
        email=data.get("email"),
        password=hashed_password
    )

    database.session.add(user)
    database.session.flush()  # <--- flush to assign user.id before commit

    # Ensure identity is string
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))

    database.session.commit()  # now commit

    return jsonify({
       "msg": "User registration successfully",
       "access_token": access_token,
       "refresh_token": refresh_token
    }), 201


 def userLogin(self):
    data = request.get_json()
    if not data:
        return {"error": "data not found"}, 400

    email = data.get('email')
    password = data.get('password')

    if not all([email, password]):
        return {"error": "email and password not found"}, 404

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if user.password.startswith("scrypt:"):
        pass
    else:
        if not check_password_hash(user.password, password):
            return jsonify({"error": "Invalid password"}), 401

    # Convert user.id to string
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))

    return jsonify({
        "msg": "Login successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user_id": user.id 
    }), 200
