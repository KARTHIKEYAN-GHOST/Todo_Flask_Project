from flask import Flask

from routes import db_committer

app = Flask(__name__)
@app.route("/", methods = ['GET', 'POST'])
@db_committer
def hl_wrl():
    return "<p>Hello wrld.</p>"

app.run(
    port=5000,
    debug=True
)