from flask import Flask

app = Flask(__name__)
users = {
    "eq2qsda2k4": {"name": "斉藤API", "email": "saito@example.com"},
    "49tj03ytiw": {"name": "佐藤API", "email": "sato@example.com"},
    "ejabty84js": {"name": "田中API", "email": "tanaka@example.com"},
}


@app.route("/user/<string:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    return user, 200


if __name__ == "__main__":
    app.run(debug=True)
