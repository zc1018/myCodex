from __future__ import annotations

from flask import Flask, jsonify, request

from requirements_system.models import (
    RequirementType,
    User,
    UserRole,
)
from requirements_system.system import RequirementSystem

app = Flask(__name__, static_folder="static", static_url_path="")
system = RequirementSystem()


def requirement_to_dict(req):
    return {
        "code": req.code,
        "title": req.title,
        "description": req.description,
        "priority": req.priority,
        "type": req.type.value,
        "status": req.status.value,
        "parent_code": req.parent_code,
    }


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.post("/api/requirements")
def create_requirement():
    data = request.get_json()
    user = User(data["user"], UserRole(data["role"]))
    req_type = RequirementType(data.get("type", "monthly"))
    parent = data.get("parent_code")
    req = system.create_requirement(
        user,
        data["title"],
        data["description"],
        int(data["priority"]),
        req_type,
        parent,
    )
    return jsonify(requirement_to_dict(req))


@app.get("/api/requirements")
def list_requirements():
    return jsonify([requirement_to_dict(r) for r in system._requirements.values()])


@app.patch("/api/requirements/<code>/priority")
def set_priority(code: str):
    data = request.get_json()
    user = User(data["user"], UserRole(data["role"]))
    system.set_priority(user, code, int(data["priority"]))
    req = system.get_requirement(code)
    return jsonify(requirement_to_dict(req))


@app.post("/api/requirements/<code>/advance")
def advance_status(code: str):
    data = request.get_json()
    user = User(data["user"], UserRole(data["role"]))
    req = system.get_requirement(code)
    flow = system._status_flow(req)
    index = flow.index(req.status)
    if index + 1 >= len(flow):
        return jsonify({"error": "already at final status"}), 400
    new_status = flow[index + 1]
    system.transition_status(user, code, new_status)
    req = system.get_requirement(code)
    return jsonify(requirement_to_dict(req))


if __name__ == "__main__":
    app.run(debug=True)
