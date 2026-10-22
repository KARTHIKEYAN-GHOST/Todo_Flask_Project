from flask import Blueprint, request, jsonify, session, render_template, redirect
from configuration.users import add_user, authorize_user

blueprint_auth = Blueprint("blue_auth", __name__)


@blueprint_auth.route("/register", methods=["GET", "POST"])
def new_user():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        result = add_user(name, email, password)
        if result["success"]:
            return redirect("/login")
    return render_template("register.html")


@blueprint_auth.route("/login", methods=["GET", "POST"])
def verify_user():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        result = authorize_user(email, password)
        if result["user_id"] == None:
            return redirect("/login")
        if result["success"]:
            session["user_id"] = result["user_id"]
            return redirect("/todo")
    return render_template("login.html")


@blueprint_auth.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return redirect("/login")
