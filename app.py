from flask import Flask, request, render_template, redirect, flash, session
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from database import get_db_connection
import os
import re

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this-key")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False
app.config["PERMANENT_SESSION_LIFETIME"] = 1800

bcrypt = Bcrypt(app)
csrf = CSRFProtect(app)

@app.route("/")
def home():
    return redirect("/register")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not username or not email or not password:
            flash("All fields are required!")
            return redirect("/register")

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Invalid email address!")
            return redirect("/register")

        if len(password) < 8:
            flash("Password must contain at least 8 characters!")
            return redirect("/register")

        conn = get_db_connection()

        existing_user = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()

        if existing_user:
            conn.close()
            flash("Email already registered!")
            return redirect("/register")

        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        conn.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_password)
        )

        conn.commit()
        conn.close()

        flash("Registration successful!")
        return redirect("/register")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            flash("All fields are required!")
            return redirect("/login")

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user and bcrypt.check_password_hash(
            user["password"], password
        ):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect("/dashboard")

        flash("Invalid email or password!")
        return redirect("/login")

    return render_template("login.html")
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        flash("Please login first!")
        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["username"]
    )
@app.route("/logout", methods=["POST"])
def logout():

   
   session.clear()
   session.permanent = True

   session["user_id"] = user["id"]
   session["username"] = user["username"]

   flash("You have successfully logged out!")

   return redirect("/login")
if __name__ == "__main__":
    app.run(debug=True)
