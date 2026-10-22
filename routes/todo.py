from flask import Blueprint, request, jsonify, session, render_template, redirect
from configuration.todo import add_todo, get_todo, update_todo, edit_todo, delete_todo

blueprint_todo = Blueprint("blue_todo", __name__)


def get_user():
    user_id = session.get("user_id")
    return user_id


@blueprint_todo.route("/api/todos", methods=["GET"])
def get_todos():
    user_id = get_user()
    if not user_id:
        return jsonify({"success": False, "message": "Kindly Login first."})
    todos = get_todo(user_id)
    return jsonify({"success": True, "todos": todos})


@blueprint_todo.route("/todo", methods=["GET"])
def todo_page():
    user_id = get_user()
    if not user_id:
        return redirect("/login")
    return render_template("todo.html")


@blueprint_todo.route("/add", methods=["POST"])
def add_to_todo():
    data = request.get_json()
    user_id = get_user()
    title = data.get("title")
    description = data.get("description")
    if not user_id:
        return jsonify({"success": False, "message": "Kindly Login first."})
    if add_todo(user_id, title, description):
        return jsonify({"success": True, "message": "Todo added Successfully."})
    else:
        return jsonify({"success": False, "message": "Todo not added."})


@blueprint_todo.route("/update", methods=["PUT"])
def update():
    data = request.get_json()
    user_id = get_user()
    unique_id = data.get("unique_id")
    if not user_id:
        return jsonify({"success": False, "message": "Kindly Login first."})
    if update_todo(user_id, unique_id):
        return jsonify({"success": True, "message": "Todo updated Successfully."})
    else:
        return jsonify({"success": False, "message": "Todo not updated."})


@blueprint_todo.route("/edit", methods=["PUT"])
def edit():
    data = request.get_json()
    user_id = get_user()
    unique_id = data.get("unique_id")
    title = data.get("title")
    description = data.get("description")
    if not user_id:
        return jsonify({"success": False, "message": "Kindly Login first."})
    if edit_todo(user_id, unique_id, title, description):
        return jsonify({"success": True, "message": "Todo edited successfully."})
    else:
        return jsonify({"success": False, "message": "Todo not edited."})


@blueprint_todo.route("/delete", methods=["DELETE"])
def remove_todo():
    data = request.get_json()
    user_id = get_user()
    unique_id = data.get("unique_id")
    if not user_id:
        return jsonify({"success": False, "message": "Kindly Login first."})
    if delete_todo(user_id, unique_id):
        return jsonify({"success": True, "message": "Todo removed Successfully."})
    else:
        return jsonify({"success": False, "message": "Todo not found."})
