from .db import db

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    email_address = db.Column(db.Text)
    

    def __init__(self, first_name, last_name, email_address, enter_text):
        self.first_name = first_name
        self.last_name = last_name
        self.email_address = email_address
        