from flask import Flask, jsonify
from flask_cors import CORS

from auth_routes import auth_bp
from salon_routes import salon_bp
from appointment_routes import appointment_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(auth_bp)
app.register_blueprint(salon_bp)
app.register_blueprint(appointment_bp)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Salon Appointment Booking System API is running!"
    })


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)