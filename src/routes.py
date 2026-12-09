from flask import Blueprint, render_template, request
from .model import Contact
from .db import db

routes = Blueprint('views', __name__)

@routes.route('/')
def home():
    Contact.query.all()
    return render_template('index.html')

@routes.route("/", methods=["post"])
def index():
    return render_template("index.html")
@routes.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        first_name = request.form.get("first")
        last_name = request.form.get("last")
        email_address = request.form.get("email")
        enter_text = request.form.get("message")

        new_contact = Contact(first_name=first_name, last_name=last_name, email_address=email_address, enter_text=enter_text)
        db.session.add(new_contact)
        db.session.commit()
        return f"Hello, Your form has been submitted."
    return render_template("index.html")

