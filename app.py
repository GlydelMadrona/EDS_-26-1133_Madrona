import os
from pathlib import Path
import pandas as pd

from flask import Flask, render_template, redirect, url_for, flash
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash

from models import db, User
from forms import RegistrationForm, LoginForm


app = Flask(__name__)

# Application configuration
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError(
        "SECRET_KEY is missing. Set it in your environment first."
    )

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///aqu03.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize extensions
db.init_app(app)
csrf = CSRFProtect(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Please sign in to access this page."


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")


# REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegistrationForm()

    if form.validate_on_submit():
        existing_user = User.query.filter(
            (User.email == form.email.data.lower()) |
            (User.username == form.username.data)
        ).first()

        if existing_user:
            flash("Email or username is already registered.", "danger")
        else:
            user = User(
                username=form.username.data,
                email=form.email.data.lower()
            )
            user.set_password(form.password.data)

            db.session.add(user)
            db.session.commit()

            flash("Account created successfully. Please sign in.", "success")
            return redirect(url_for("login"))

    return render_template("register.html", form=form)


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(
            email=form.email.data.lower()
        ).first()

        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Welcome back!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html", form=form)


# PROTECTED DASHBOARD
@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


# PROTECTED ANALYSIS PAGE

@app.route("/analysis")
@login_required
def analysis():

    # Locate statistical output files
    TABLE_FOLDER = (
        Path(__file__).parent / "outputs" / "tables"
    )

    # Load CSV results
    descriptive_stats = pd.read_csv(
        TABLE_FOLDER / "descriptive_statistics.csv"
    ).to_dict(orient="records")

    correlation_results = pd.read_csv(
        TABLE_FOLDER / "correlation_results.csv"
    ).to_dict(orient="records")

    outlier_data = pd.read_csv(
        TABLE_FOLDER / "outlier_assessment.csv"
    )

    overall_outliers = outlier_data[
        outlier_data["Group"] == "Overall Dataset"
    ].to_dict(orient="records")

    group_comparison = pd.read_csv(
        TABLE_FOLDER / "group_comparison_results.csv"
    ).to_dict(orient="records")

    pond_summary = pd.read_csv(
        TABLE_FOLDER / "pond_group_summary.csv"
    ).to_dict(orient="records")

    return render_template(
        "analysis.html",
        descriptive_stats=descriptive_stats,
        correlation_results=correlation_results,
        overall_outliers=overall_outliers,
        group_comparison=group_comparison,
        pond_summary=pond_summary
    )



# ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")


# LOGOUT
@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have successfully signed out.", "success")
    return redirect(url_for("login"))


# CREATE DATABASE AND RUN APP
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
