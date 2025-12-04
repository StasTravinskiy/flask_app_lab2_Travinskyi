from flask import render_template, request
from . import users_bp

@users_bp.route("/hi/<name>")
def hi(name):
    age = request.args.get("age", "")
    return render_template("users/hi.html", name=name, age=age)
