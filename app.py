from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)

@app.route("/")
def index():
    return redirect(url_for("resume"))

@app.route("/resume")
def resume():
    title = "Резюме"
    return render_template("resume.html", title=title)

@app.route("/contacts", methods=["GET", "POST"])
def contacts():
    title = "Контакти"
    submitted = False
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")
        submitted = True
    return render_template("contacts.html", title=title, submitted=submitted)

if __name__ == "__main__":
    app.run(debug=True)
