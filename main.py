from flask import Flask,render_template
from uuid import UUID

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return "about page"

@app.route("/user/<name>/<collage>")
def user(name,collage):
    return f"Hallo {name} wellcome to {collage}"

@app.route("/users/<string:id>")
def users(id):
    return f"Hallo your id is = {id}"

@app.route("/price/<float:amount>")
def price(amount):
    return f"yout amount is = {amount}"


if __name__ == "__main__":
    app.run(debug=True)