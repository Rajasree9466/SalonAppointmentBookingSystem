
from flask import Blueprint, request, jsonify
from bson import ObjectId
from functools import wraps

from db import appointments, salons, services, stylists, users
from auth import decode_token


appointment_bp = Blueprint(
    "appointments", __name__, url_prefix="/api/appointments"
)


def token_required(manager_only=False):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            token = request.headers.get("Authorization", "")

            if not token.startswith("Bearer "):
                return jsonify({
                    "error": "Authentication required"
                }), 401

            try:
                user = decode_token(token.split(" ", 1)[1])
            except Exception:
                return jsonify({
                    "error": "Invalid or expired token"
                }), 401

            if manager_only and user.get("role") != "manager":
                return jsonify({
                    "error": "Manager access required"
                }), 403

            return function(user, *args, **kwargs)

        return wrapper
    return decorator


# CREATE APPOINTMENT
@appointment_bp.route("", methods=["POST"])
@token_required()
def create_appointment(user):

    if user.get("role") != "customer":
        return jsonify({
            "error": "Only customers can book appointments"
        }), 403

    data = request.get_json() or {}

    salon_id = data.get("salon_id", "")
    service_id = data.get("service_id", "")
    stylist_id = data.get("stylist_id", "")
    date = data.get("date", "").strip()
    time = data.get("time", "").strip()

    if not all([salon_id, service_id, stylist_id, date, time]):
        return jsonify({
            "error": "All booking fields are required"
        }), 400

    try:
        salon_oid = ObjectId(salon_id)
        service_oid = ObjectId(service_id)
        stylist_oid = ObjectId(stylist_id)
        customer_oid = ObjectId(user["user_id"])
    except Exception:
        return jsonify({
            "error": "Invalid booking ID"
        }), 400

    salon = salons.find_one({
        "_id": salon_oid
    })

    service = services.find_one({
        "_id": service_oid,
        "salon_id": {"$in": [salon_id, salon_oid]}
    })

    stylist = stylists.find_one({
        "_id": stylist_oid,
        "salon_id": {"$in": [salon_id, salon_oid]}
    })

    if not salon or not service or not stylist:
        return jsonify({
            "error": "Invalid booking selection"
        }), 404

    existing = appointments.find_one({
        "stylist_id": stylist_oid,
        "date": date,
        "time": time,
        "status": {"$ne": "Cancelled"}
    })

    if existing:
        return jsonify({
            "error": "This time slot is already booked"
        }), 409

    appointment = {
        "customer_id": customer_oid,
        "salon_id": salon_oid,
        "service_id": service_oid,
        "stylist_id": stylist_oid,
        "date": date,
        "time": time,
        "status": "Confirmed"
    }

    result = appointments.insert_one(appointment)

    return jsonify({
        "message": "Appointment booked successfully",
        "appointment_id": str(result.inserted_id)
    }), 201


# GET APPOINTMENTS WITH NAMES
@appointment_bp.route("", methods=["GET"])
@token_required()
def get_appointments(user):

    if user.get("role") == "manager":
        if not ObjectId.is_valid(user.get("salon_id", "")):
            return jsonify({
                "error": "Invalid manager salon ID"
            }), 400

        query = {
            "salon_id": ObjectId(user["salon_id"])
        }

    else:
        query = {
            "customer_id": ObjectId(user["user_id"])
        }

    result = []

    for item in appointments.find(query).sort("date", 1):

        customer = users.find_one({
            "_id": item["customer_id"]
        })

        service = services.find_one({
            "_id": item["service_id"]
        })

        stylist = stylists.find_one({
            "_id": item["stylist_id"]
        })

        salon = salons.find_one({
            "_id": item["salon_id"]
        })

        result.append({
            "id": str(item["_id"]),
            "date": item["date"],
            "time": item["time"],
            "status": item["status"],

            "salon_id": str(item["salon_id"]),
            "salon_name": salon.get("name", "N/A") if salon else "N/A",

            "service_id": str(item["service_id"]),
            "service_name": service.get("name", "N/A") if service else "N/A",

            "stylist_id": str(item["stylist_id"]),
            "stylist_name": stylist.get("name", "N/A") if stylist else "N/A",

            "customer_id": str(item["customer_id"]),
            "customer_name": customer.get("name", "N/A") if customer else "N/A"
        })

    return jsonify(result), 200


# UPDATE APPOINTMENT STATUS
@appointment_bp.route("/<appointment_id>/status", methods=["PATCH"])
@token_required(manager_only=True)
def update_status(user, appointment_id):

    data = request.get_json() or {}
    status = data.get("status")

    allowed_statuses = [
        "Confirmed",
        "Completed",
        "Cancelled"
    ]

    if status not in allowed_statuses:
        return jsonify({
            "error": "Invalid appointment status"
        }), 400

    if not ObjectId.is_valid(appointment_id):
        return jsonify({
            "error": "Invalid appointment ID"
        }), 400

    if not ObjectId.is_valid(user.get("salon_id", "")):
        return jsonify({
            "error": "Invalid manager salon ID"
        }), 400

    appointment_filter = {
        "_id": ObjectId(appointment_id),
        "salon_id": ObjectId(user["salon_id"])
    }

    result = appointments.update_one(
        appointment_filter,
        {
            "$set": {
                "status": status
            }
        }
    )

    saved_appointment = appointments.find_one(
        appointment_filter
    )

    print("Requested status:", status)
    print("Matched documents:", result.matched_count)
    print("Modified documents:", result.modified_count)
    print(
        "Saved database status:",
        saved_appointment.get("status") if saved_appointment else "Not found"
    )

    if not saved_appointment:
        return jsonify({
            "error": "Appointment not found"
        }), 404

    if saved_appointment.get("status") != status:
        return jsonify({
            "error": "Appointment status was not saved correctly"
        }), 500

    return jsonify({
        "message": "Appointment status updated successfully",
        "status": saved_appointment["status"]
    }), 200
