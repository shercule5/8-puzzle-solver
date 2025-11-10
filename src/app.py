from flask import Flask, request, jsonify, send_from_directory
from solver import solve_astar  # uses the wrapper above
import os

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), "..", "static"))

@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.get("/api/solve")
def api_solve():
    start = request.args.get("start", "724506831")
    goal  = request.args.get("goal",  "123456780")
    states = solve_astar(start, goal)
    if not states:
        return jsonify({"error": "no solution or invalid start state"}), 400
    return jsonify({"states": states})

if __name__ == "__main__":
    # python app.py
    app.run(debug=True)
