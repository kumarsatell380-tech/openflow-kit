from flask import Flask, jsonify, request
from agents import AGENTS

app = Flask(__name__)


@app.route("/")
def home():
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
