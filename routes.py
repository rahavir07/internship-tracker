from flask import Blueprint, render_template, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from extensions import db
import models

from forms import RegistrationForm, LoginForm, ApplicationForm

main = Blueprint("main", __name__)


# ==========================
# HOME
# ==========================

@main.route("/")
def home():
    return render_template("index.html")


# ==========================
# REGISTER
# ==========================

@main.route("/register", methods=["GET", "POST"])
def register():

    form = RegistrationForm()

    if form.validate_on_submit():

        existing_user = models.User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_user:
            flash("Email already registered.", "danger")
            return redirect(url_for("main.register"))

        hashed_password = generate_password_hash(
            form.password.data
        )

        new_user = models.User(
            full_name=form.full_name.data,
            email=form.email.data,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful. Please Login.", "success")

        return redirect(url_for("main.login"))

    return render_template(
        "register.html",
        form=form
    )


# ==========================
# LOGIN
# ==========================

@main.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        user = models.User.query.filter_by(
            email=form.email.data
        ).first()

        if user and check_password_hash(
            user.password,
            form.password.data
        ):

            login_user(user)

            flash(
                "Login Successful",
                "success"
            )

            return redirect(
                url_for("main.dashboard")
            )

        flash(
            "Invalid Email or Password",
            "danger"
        )

    return render_template(
        "login.html",
        form=form
    )


# ==========================
# LOGOUT
# ==========================

@main.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Logged out successfully.",
        "info"
    )

    return redirect(
        url_for("main.login")
    )
# ==========================
# DASHBOARD
# ==========================

@main.route("/dashboard")
@login_required
def dashboard():

    applications = models.Application.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "dashboard.html",
        applications=applications
    )


# ==========================
# APPLICATION LIST
# ==========================

@main.route("/applications")
@login_required
def applications():

    applications = models.Application.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "applications.html",
        applications=applications
    )


# ==========================
# ADD APPLICATION
# ==========================

@main.route("/add_application", methods=["GET", "POST"])
@login_required
def add_application():

    form = ApplicationForm()

    if form.validate_on_submit():

        application = models.Application(

            company_name=form.company_name.data,

            job_role=form.job_role.data,

            location=form.location.data,

            application_date=form.application_date.data,

            status=form.status.data,

            interview_date=form.interview_date.data,

            notes=form.notes.data,

            user_id=current_user.id
        )

        db.session.add(application)
        db.session.commit()

        flash(
            "Application Added Successfully",
            "success"
        )

        return redirect(
            url_for("main.applications")
        )

    return render_template(
        "add_application.html",
        form=form
    )


# ==========================
# PROFILE
# ==========================

@main.route("/profile")
@login_required
def profile():

    return render_template(
        "profile.html"
    )
# ==========================
# EDIT APPLICATION
# ==========================

@main.route("/edit_application/<int:id>", methods=["GET", "POST"])
@login_required
def edit_application(id):

    application = models.Application.query.get_or_404(id)

    # Prevent editing someone else's application
    if application.user_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for("main.applications"))

    form = ApplicationForm()

    if form.validate_on_submit():

        application.company_name = form.company_name.data
        application.job_role = form.job_role.data
        application.location = form.location.data
        application.application_date = form.application_date.data
        application.status = form.status.data
        application.interview_date = form.interview_date.data
        application.notes = form.notes.data

        db.session.commit()

        flash("Application updated successfully.", "success")

        return redirect(url_for("main.applications"))

    # Fill form with existing data
    form.company_name.data = application.company_name
    form.job_role.data = application.job_role
    form.location.data = application.location
    form.application_date.data = application.application_date
    form.status.data = application.status
    form.interview_date.data = application.interview_date
    form.notes.data = application.notes

    return render_template(
        "edit_application.html",
        form=form
    )


# ==========================
# DELETE APPLICATION
# ==========================

@main.route("/delete_application/<int:id>")
@login_required
def delete_application(id):

    application = models.Application.query.get_or_404(id)

    if application.user_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for("main.applications"))

    db.session.delete(application)
    db.session.commit()

    flash("Application deleted successfully.", "success")

    return redirect(url_for("main.applications"))


# ==========================
# 404 ERROR
# ==========================

@main.app_errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404