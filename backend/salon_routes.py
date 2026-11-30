
from flask import Blueprint, request, jsonify
from bson import ObjectId
from functools import wraps

from db import salons, services, stylists
from auth import decode_token

salon_bp = Blueprint("salons", __name__, url_prefix="/api")


def manager_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization", "")

        if not token.startswith("Bearer "):
            return jsonify({"error": "Authentication required"}), 401

        try:
            user = decode_token(token.split(" ", 1)[1])
        except Exception:
            return jsonify({"error": "Invalid or expired token"}), 401

        if user.get("role") != "manager":
            return jsonify({"error": "Manager access required"}), 403

        return function(user, *args, **kwargs)

    return wrapper


# Get all salons
@salon_bp.route("/salons", methods=["GET"])
def get_salons():
    result = []

    for salon in salons.find():
        result.append({
            "id": str(salon["_id"]),
            "name": salon["name"]
        })

    return jsonify(result), 200


# Get services for a salon
@salon_bp.route("/salons/<salon_id>/services", methods=["GET"])
def get_services(salon_id):
    if not ObjectId.is_valid(salon_id):
        return jsonify({"error": "Invalid salon ID"}), 400

    result = []

    for service in services.find({
        "salon_id": ObjectId(salon_id)
    }):
        result.append({
            "id": str(service["_id"]),
            "name": service["name"],
            "price": service["price"],
            "duration": service["duration"]
        })

    return jsonify(result), 200


# Add a service
@salon_bp.route("/salons/<salon_id>/services", methods=["POST"])
@manager_required
def add_service(user, salon_id):
    if not ObjectId.is_valid(salon_id):
        return jsonify({"error": "Invalid salon ID"}), 400

    if user.get("salon_id") != salon_id:
        return jsonify({
            "error": "You can only manage your own salon"
        }), 403

    data = request.get_json() or {}

    name = data.get("name", "").strip()
    price = data.get("price")
    duration = data.get("duration")

    if not name or price is None or duration is None:
        return jsonify({
            "error": "Name, price and duration are required"
        }), 400

    try:
        price = float(price)
        duration = int(duration)
    except (ValueError, TypeError):
        return jsonify({
            "error": "Price and duration must be valid numbers"
        }), 400

    if price <= 0 or duration <= 0:
        return jsonify({
            "error": "Price and duration must be greater than zero"
        }), 400

    service = {
        "salon_id": ObjectId(salon_id),
        "name": name,
        "price": price,
        "duration": duration
    }

    result = services.insert_one(service)

    return jsonify({
        "message": "Service added successfully",
        "service_id": str(result.inserted_id)
    }), 201


# Add a stylist
@salon_bp.route("/salons/<salon_id>/stylists", methods=["POST"])
@manager_required
def add_stylist(user, salon_id):
    if not ObjectId.is_valid(salon_id):
        return jsonify({"error": "Invalid salon ID"}), 400

    if user.get("salon_id") != salon_id:
        return jsonify({
            "error": "You can only manage your own salon"
        }), 403

    data = request.get_json() or {}
    name = data.get("name", "").strip()

    if not name:
        return jsonify({
            "error": "Stylist name is required"
        }), 400

    stylist = {
        "salon_id": salon_id,
        "name": name
    }

    result = stylists.insert_one(stylist)

    return jsonify({
        "message": "Stylist added successfully",
        "stylist_id": str(result.inserted_id)
    }), 201


# Get stylists for a salon
@salon_bp.route("/salons/<salon_id>/stylists", methods=["GET"])
def get_stylists(salon_id):
    if not ObjectId.is_valid(salon_id):
        return jsonify({"error": "Invalid salon ID"}), 400

    result = []

    for stylist in stylists.find({
        "salon_id": salon_id
    }):
        result.append({
            "id": str(stylist["_id"]),
            "name": stylist["name"]
        })

    return jsonify(result), 200
