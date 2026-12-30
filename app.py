from flask import Flask, jsonify

app = Flask(__name__)

notes = [
    {"id": 1, "title": "First note"},
    {"id": 2, "title": "Second note"}
]

@app.route("/")
def home():
    return jsonify({"message": "Welcome to DevDeploy Project"})

@app.route("/notes")
def get_notes():
    return jsonify(notes)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)