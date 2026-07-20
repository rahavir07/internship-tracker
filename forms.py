from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    SelectField,
    TextAreaField,
)
from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo
)


# ==========================
# Registration Form
# ==========================

class RegistrationForm(FlaskForm):

    full_name = StringField(
        "Full Name",
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6)]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match.")
        ]
    )

    submit = SubmitField("Register")


# ==========================
# Login Form
# ==========================

class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")


# ==========================
# Application Form
# ==========================

class ApplicationForm(FlaskForm):

    company_name = StringField(
        "Company Name",
        validators=[DataRequired()]
    )

    job_role = StringField(
        "Job Role",
        validators=[DataRequired()]
    )

    location = StringField("Location")

    application_date = StringField(
    "Application Date"
)

    status = SelectField(
        "Status",
        choices=[
            ("Applied", "Applied"),
            ("Shortlisted", "Shortlisted"),
            ("Interview", "Interview"),
            ("Selected", "Selected"),
            ("Rejected", "Rejected")
        ]
    )

    interview_date = StringField(
    "Interview Date"
)

    notes = TextAreaField("Notes")

    submit = SubmitField("Save Application")