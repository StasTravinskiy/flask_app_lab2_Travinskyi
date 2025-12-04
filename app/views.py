from flask import Blueprint, render_template, redirect, url_for

main_bp = Blueprint('main', __name__, template_folder='templates')

@main_bp.route("/")
def index():
    return redirect(url_for('users.hi', name='Visitor'))

@main_bp.route("/resume")
def resume():
    return render_template("resume.html", title="Резюме")

@main_bp.route("/contacts")
def contacts():
    return render_template("contacts.html", title="Контакти")
