from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user store
users = {}

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    user_id = str(len(users) + 1)
    users[user_id] = data
    return jsonify({"message": "User added", "id": user_id}), 201

@app.route("/users/<user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id in users:
        users[user_id] = request.json
        return jsonify({"message": "User updated"})
    return jsonify({"error": "User not found"}), 404

@app.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted"})
    return jsonify({"error": "User not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
