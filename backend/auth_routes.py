from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import users, salons
from auth import hash_password, verify_password, generate_token

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    role = data.get("role", "customer")
    salon_name = data.get("salon_name", "").strip()

    if not name or not email or not password:
        return jsonify({"error": "All required fields must be filled"}), 400

    if len(password) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400

    if role not in ["customer", "manager"]:
        return jsonify({"error": "Invalid user role"}), 400

    if role == "manager" and not salon_name:
        return jsonify({"error": "Salon name is required for managers"}), 400

    if users.find_one({"email": email}):
        return jsonify({"error": "Email already registered"}), 409

    salon_id = None

    if role == "manager":
        salon_result = salons.insert_one({
            "name": salon_name,
            "manager_email": email
        })
        salon_id = salon_result.inserted_id

    user = {
        "name": name,
        "email": email,
        "password": hash_password(password),
        "role": role,
        "salon_id": salon_id
    }

    result = users.insert_one(user)

    return jsonify({
        "message": "Registration successful",
        "user_id": str(result.inserted_id)
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = users.find_one({"email": email})

    if not user or not verify_password(password, user["password"]):
        return jsonify({"error": "Invalid email or password"}), 401

    token = generate_token(
        user["_id"],
        user["role"],
        user.get("salon_id")
    )

    return jsonify({
        "message": "Login successful",
        "token": token,
        "user": {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"],
            "role": user["role"],
            "salon_id": str(user["salon_id"]) if user.get("salon_id") else None
        }
    }), 200