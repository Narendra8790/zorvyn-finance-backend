from flask import Blueprint, request, jsonify, current_app
from werkzeug.security import generate_password_hash, check_password_hash
import jwt, datetime
from .models import db, User
from .auth import role_required

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/api/auth/login", methods=["POST"])
def login():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()
    if user and check_password_hash(user.password_hash, data["password"]):
        token = jwt.encode({
            "id": user.id,
            "role": user.role,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, current_app.config["SECRET_KEY"], algorithm="HS256")
        return jsonify({"token": token})
    return jsonify({"error": "Invalid"}), 401

@auth_bp.route("/api/users", methods=["POST"])
@role_required(["admin"])
def create_user():
    data = request.json
    user = User(username=data["username"],
                password_hash=generate_password_hash(data["password"]),
                role=data["role"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"msg": "created"})
