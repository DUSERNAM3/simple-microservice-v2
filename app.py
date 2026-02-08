from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "Welcome to the microservice!"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/hello/<name>")
def hello(name):
    return jsonify({"greeting": f"Hello, {name}!"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
