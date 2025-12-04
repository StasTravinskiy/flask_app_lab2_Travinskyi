from flask import render_template
from . import products_bp

@products_bp.route("/")
def list_products():
    products = [
        {"id": 1, "name": "Товар A"},
        {"id": 2, "name": "Товар B"},
    ]
    return render_template("products/list.html", products=products)
