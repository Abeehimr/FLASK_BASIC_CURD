from flask import Flask, jsonify, request
from models import db, User

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    output = [user.to_dict() for user in users]
    return jsonify(output), 200

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = User.query.get(user_id)
    if user:
        return jsonify(user.to_dict()), 200
    else:
        return jsonify({"error": "User not found"}), 404
    

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "email")):
        return jsonify({"error": "Invalid data"}), 400
    
    new_user = User(name=data["name"], email=data["email"])
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify(new_user.to_dict()), 201

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid data"}), 400
    
    user.name = data.get("name", user.name)
    user.email = data.get("email", user.email)
    
    db.session.commit()
    
    return jsonify(user.to_dict()), 200


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({"message": "User deleted"}), 200


def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()