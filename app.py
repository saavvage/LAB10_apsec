from flask import Flask, jsonify
from config import get_settings

settings = get_settings()

app = Flask(__name__)
app.config["SECRET_KEY"] = settings["SECRET_KEY"]


@app.route("/")
def index():
    return jsonify({
        "app": "Secure Secrets Demo",
        "debug": settings["debug"],
        "secret_key_length": len(settings["SECRET_KEY"]) if settings["SECRET_KEY"] else 0,
        "db_password_set": bool(settings["DB_PASSWORD"])
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
