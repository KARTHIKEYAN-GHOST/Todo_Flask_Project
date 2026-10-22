import os
from flask import Flask, redirect
from flask_session import Session
from routes.todo import blueprint_todo
from routes.authorization import blueprint_auth

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["FLASK_SECRET_KEY"]
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

Session(app)

app.register_blueprint(blueprint_todo)
app.register_blueprint(blueprint_auth)


@app.route("/", methods=["GET", "POST"])
def main():
    return redirect("/login")


if __name__ == "__main__":
    app.run(port=5000, debug=True)
