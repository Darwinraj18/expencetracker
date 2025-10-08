from flask import Flask, jsonify, request, render_template
from database import database
from config import Config
from flask_restful import Api
from model.UserModel import User
from controller.userController import userController
from controller.expenceController import expenceController
from model.expenceModel import Expence
from model.budgetModel import Budget

from flask_jwt_extended import JWTManager,create_access_token,jwt_required,get_jwt_identity
app = Flask(__name__)

app.config['JWT_SECRET_KEY'] = 'Dmlorhrgajnmw'
app.config.from_object(Config)
jwt = JWTManager(app)
database.init_app(app)

with app.app_context():
 database.create_all()

api = Api(app)

usercontroller = userController()
app.add_url_rule("/userRegistration",view_func=usercontroller.userRegistration,methods=["POST"])
app.add_url_rule("/userLogin",view_func=usercontroller.userLogin,methods=["POST"])
app.add_url_rule("/userDetails/<int:id>",view_func=usercontroller.userDetails,methods=["PUT"])

app.add_url_rule("/getUserDetails/<int:id>",view_func=usercontroller.getUserDetails,methods=["GET"])

expencecontroller =expenceController()
app.add_url_rule(
    "/createExpence",
    view_func=lambda: expencecontroller.createExpence(),
    methods=["POST"]
)
app.add_url_rule(
    "/addBudget",
    view_func=expencecontroller.addBudget,
    methods=["POST"]
)

app.add_url_rule("/getBudget/<int:id>",view_func=expencecontroller.getBudget,methods=['GET'])
app.add_url_rule("/getExpence/<int:userId>",view_func=expencecontroller.getExpence,methods=['GET'])
app.add_url_rule("/deleteExpence/<int:id>",view_func=expencecontroller.deleteExpence,methods=['DELETE'])
app.add_url_rule("/updateExpence/<int:id>",view_func=expencecontroller.updateExpence,methods=['PUT'])




# =======================
# HTML Form Pages
# =======================
@app.route("/landing")
def landing_page():
    return render_template("landing.html")
@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/home")
def home_page():
    return render_template("home.html")
if __name__ == "__main__":
    app.run(debug=True)