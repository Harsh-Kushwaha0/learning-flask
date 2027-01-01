from flask import Flask,render_template,request
from uuid import UUID

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search():
    name = request.args.get("name",'guest')
    return f"Hallo {name}"

if __name__ == "__main__":
    app.run(debug=True)