import os
import uuid
import requests
import base64
from datetime import datetime

from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from .models import Case, Solution, User, Order
from . import db

views = Blueprint("views", __name__)


# =========================
# HOME
# =========================
@views.route("/")
@login_required
def home():
    return render_template("home.html", user=current_user)


# =========================
# CAUSES (FIXED - REQUIRED)
# =========================
@views.route("/causes")
@login_required
def causes():
    return render_template("causes.html", user=current_user)


# =========================
@views.route("/cases")
@login_required
def cases():
    return render_template("cases.html", user=current_user)
# CONTACT
# =========================
@views.route("/contacts", methods=["GET", "POST"])
@login_required
def contact():

    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")

        if not name or not message:
            flash("Please fill all fields", "error")
            return redirect(url_for("views.contact"))

        flash("Message sent successfully!", "success")
        return redirect(url_for("views.contact"))

    return render_template("contacts.html", user=current_user)


# =========================
#solution
@views.route("/solutions")
@login_required
def solutions():
    return render_template("solutions.html", user=current_user)

# PRODUCTS
# =========================
@views.route("/products")
@login_required
def products():
    return render_template("products.html", user=current_user)


# =========================
# ORDER (BUSINESS LOGIC)
# =========================
@views.route("/order/<product>", methods=["GET", "POST"])
@login_required
def order(product):

    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")
        quantity = int(request.form.get("quantity"))

        if not name or not phone:
            flash("Missing details", "error")
            return redirect(url_for("views.products"))

        amount = 2500 * quantity

        new_order = Order(
            name=name,
            phone=phone,
            product=product,
            quantity=quantity,
            amount=amount,
            status="PENDING"
        )

        db.session.add(new_order)
        db.session.commit()

        flash("Order placed successfully!", "success")
        return redirect(url_for("views.products"))

    return render_template("order.html", product=product, user=current_user)


# =========================
# ADMIN TEST (SAFE)
# =========================
@views.route("/admin")
@login_required
def admin():
    if not current_user.is_admin:
        flash("Access denied", "error")
        return redirect(url_for("views.home"))

    orders = Order.query.order_by(Order.id.desc()).all()
    return render_template("admin.html", orders=orders, user=current_user)