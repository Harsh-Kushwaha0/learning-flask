from flask import Flask,render_template,request
from uuid import UUID

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    name = "Harsh kushwaha"
    city = "Raipur"
    price = 800
    return render_template("about.html",name=name,city=city,price=price)

if __name__ == "__main__":
    app.run(debug=True)