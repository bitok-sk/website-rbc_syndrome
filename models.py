from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    first_name = db.Column(db.String(150), nullable=False)

    is_admin = db.Column(db.Boolean, default=False, nullable=False)

    cases = db.relationship('Case', backref='author', lazy=True)
    solutions = db.relationship('Solution', backref='owner', lazy=True)


class Case(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    observation = db.Column(db.Text, nullable=False)

    date_created = db.Column(db.DateTime(timezone=True), server_default=func.now())

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)


class Solution(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

    filename = db.Column(db.String(300), nullable=False)
    filetype = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    date_created = db.Column(db.DateTime(timezone=True), server_default=func.now())

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    product = db.Column(db.String(100))
    quantity = db.Column(db.Integer)
    status = db.Column(db.String(20), default="Pending")
    date_created = db.Column(db.DateTime, default=db.func.now())