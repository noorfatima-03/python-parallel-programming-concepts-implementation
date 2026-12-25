from flask import Flask, jsonify

app = Flask(__name__)

districts = {
    "Harbor-District": {
        "rainfall": 90,
        "water_level": 85
    },
    "Riverside": {
        "rainfall": 75,
        "water_level": 80
    },
    "Green-Park": {
        "rainfall": 35,
        "water_level": 25
    },
    "North-Market": {
        "rainfall": 95,
        "water_level": 90
    }
}


def calculate_risk(rainfall, water_level):
    score = int(rainfall * 0.4 + water_level * 0.6)

    if score >= 75:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 35:
        level = "MODERATE"
    else:
        level = "LOW"

    return score, level


@app.route("/")
def home():
    return jsonify({
        "message": "Smart City Flood Alert API is running!",
        "status": "Active",
        "total_districts": len(districts)
    })


@app.route("/districts")
def get_districts():
    return jsonify(districts)


@app.route("/risk/<district_name>")
def get_risk(district_name):
    if district_name not in districts:
        return jsonify({
            "error": "District not found"
        }), 404

    data = districts[district_name]

    score, level = calculate_risk(
        data["rainfall"],
        data["water_level"]
    )

    return jsonify({
        "district": district_name,
        "rainfall": data["rainfall"],
        "water_level": data["water_level"],
        "risk_score": score,
        "risk_level": level
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
