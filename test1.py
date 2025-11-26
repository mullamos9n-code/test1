from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def index():
    user_input = request.args.get("name", "")
    return f"<h1>Hello {user_input}</h1>"
