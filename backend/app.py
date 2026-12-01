import os

from flask import Flask, jsonify, request, send_from_directory
from dotenv import load_dotenv
from agents import AGENTS

load_dotenv()

FRONTEND = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=None)


@app.route("/")
def home():
    return send_from_directory(FRONTEND, "index.html")


@app.route("/<path:filename>")
def assets(filename):
    return send_from_directory(FRONTEND, filename)


@app.route("/health")
def health():
    return jsonify(status="OpenFlow Kit running")


@app.route("/agents")
def list_agents():
    return jsonify(agents=list(AGENTS.keys()))


@app.route("/run", methods=["POST"])
def run_agent():
    data = request.get_json(silent=True) or {}
    agent = AGENTS.get(data.get("agent"))
    if agent is None:
        return jsonify(error="Unknown agent"), 404
    return jsonify(agent.run(data.get("task", "")))


if __name__ == "__main__":
    app.run(debug=True)
