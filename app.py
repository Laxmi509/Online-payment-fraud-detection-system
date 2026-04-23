from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import pickle
import pandas as pd
import os

app = Flask(__name__)

# -------------------------
# Database Configuration
# -------------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fraud_detection.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-change-this'

db = SQLAlchemy(app)

# -------------------------
# User Model
# -------------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)

# Create database tables
with app.app_context():
    db.create_all()

# -------------------------
# Load trained objects
# -------------------------
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("type_encoder.pkl", "rb") as f:
    type_encoder = pickle.load(f)


# -------------------------
# Routes
# -------------------------
@app.route("/service")
def service():
    return render_template("service.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route('/index')
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        
        # Query database for user
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['email'] = user.email
            return redirect("/index")
        else:
            return render_template("login.html", error="Invalid email or password")
    
    return render_template("login.html")

# @app.route("/register")
# def register():
#     return render_template("register.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        confirm = request.form.get("confirm_password")

        # check password match
        if password != confirm:
            return render_template("register.html", error="Passwords do not match")

        # check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return render_template("register.html", error="Email already registered")

        # create new user
        new_user = User(email=email)
        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        return redirect("/")  # go to login page

    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()   # remove user session
    return redirect("/")   # go to login page


@app.route("/predict", methods=["POST"])
def predict():

    try:
        step = float(request.form["step"])
        tx_type = request.form["type"]
        amount = float(request.form["amount"])
        oldbalanceOrg = float(request.form["oldbalanceOrg"])
        newbalanceOrig = float(request.form["newbalanceOrig"])
        oldbalanceDest = float(request.form["oldbalanceDest"])
        newbalanceDest = float(request.form["newbalanceDest"])

        tx_type_enc = type_encoder.transform([tx_type])[0]

        input_df = pd.DataFrame([{
            "step": step,
            "type": tx_type_enc,
            "amount": amount,
            "oldbalanceOrg": oldbalanceOrg,
            "newbalanceOrig": newbalanceOrig,
            "oldbalanceDest": oldbalanceDest,
            "newbalanceDest": newbalanceDest
        }])

        prediction = model.predict(input_df)[0]
        prob = model.predict_proba(input_df)[0][1]

        result = "Fraud Transaction" if prediction == 1 else "Legitimate Transaction / Non Fraud"

        return render_template(
            "result.html",
            prediction_text=result,
            probability=round(prob, 4),
            step=request.form["step"],
            type_=tx_type,
            amount=request.form["amount"],
            old_bal_s=request.form["oldbalanceOrg"],
            new_bal_s=request.form["newbalanceOrig"],
            old_bal_r=request.form["oldbalanceDest"],
            new_bal_r=request.form["newbalanceDest"]
        )

    except Exception as e:
        return render_template(
            "result.html",
            prediction_text=f"Error : {str(e)}",
            step="", type_="", amount="",
            old_bal_s="", new_bal_s="",
            old_bal_r="", new_bal_r=""
        )
if __name__ == "__main__":
    app.run(debug=True)

