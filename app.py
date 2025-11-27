from flask import Flask, jsonify, request
from connections import coll
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
# Store last submitted data
last_data = None

@app.route("/", methods=["GET"])
def home():
    return "Flask backend is running. Use GET or POST /api/submit to send data."

@app.route("/api/get", methods=["GET"])
def api_get():
    names = coll.find()
    result = []
    for name in names:
        if "value" in name:
            result.append(name["value"])
    return jsonify({"data": result}), 200

@app.route("/api/add/<name>")
def add(name):
    coll.insert_one({'value':name})

    return jsonify({'message': 'Added'})


@app.route("/api/submit", methods=["GET", "POST"])
def submit():
    global last_data

    if request.method == "POST":
        # Read JSON body
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "error": "JSON body required"}), 400

        name = data.get("name")
        email = data.get("email")
        message = data.get("message")

        if not name or not email or not message:
            return jsonify({"success": False, "error": "name, email, and message required"}), 400

        last_data = {"name": name, "email": email, "message": message}
        return jsonify({"success": True, "received": last_data})

    else:
        # GET request
        # Check if query parameters exist
        name = request.args.get("name")
        email = request.args.get("email")
        message = request.args.get("message")

        if name and email and message:
            # Update last_data if query params are provided
            last_data = {"name": name, "email": email, "message": message}
            return jsonify({"success": True, "received": last_data})
        elif last_data:
            # If no query params, return last submitted data
            return jsonify({"success": True, "received": last_data})
        else:
            return jsonify({"success": False, "error": "No data submitted yet"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
