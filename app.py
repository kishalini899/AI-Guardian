import os
from flask import Flask, render_template, jsonify, request
from models.sensor_engine import sensor_engine
from models.ai_model import AIPredictionEngine
from utils.report_generator import ReportGenerator

app = Flask(__name__)

# ----------------------------
# HTML PAGE ROUTES
# ----------------------------

@app.route('/')
def index():
    return render_template('index.html', page="home")

@app.route('/about')
def about():
    return render_template('about.html', page="about")

@app.route('/components')
def components():
    return render_template('components.html', page="components")

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', page="dashboard")

@app.route('/prediction')
def prediction():
    return render_template('prediction.html', page="prediction")

@app.route('/alerts', methods=['GET'])
def alerts():
    if request.headers.get('Accept') == 'application/json' or request.args.get('format') == 'json':
        return jsonify({
            "status": "success",
            "alerts": sensor_engine.alerts
        })
    return render_template('alerts.html', page="alerts")

@app.route('/control')
def control():
    return render_template('control.html', page="control")

@app.route('/reports')
def reports():
    return render_template('reports.html', page="reports")

@app.route('/team')
def team():
    return render_template('team.html', page="team")

@app.route('/contact')
def contact():
    return render_template('contact.html', page="contact")


# ----------------------------
# REST API ENDPOINTS FOR HARDWARE & UI
# ----------------------------

@app.route('/sensor-data', methods=['GET', 'POST'])
def handle_sensor_data():
    if request.method == 'POST':
        payload = request.get_json(silent=True) or request.form.to_dict()
        if not payload:
            return jsonify({"status": "error", "message": "Invalid or missing JSON payload"}), 400
        updated_state = sensor_engine.update_from_esp32(payload)
        return jsonify({"status": "success", "data": updated_state})
    else:
        return jsonify(sensor_engine.get_state())

@app.route('/predict', methods=['GET', 'POST'])
def get_prediction():
    state = sensor_engine.get_state()
    if request.method == 'POST':
        override_data = request.get_json(silent=True) or {}
        state.update(override_data)
    result = AIPredictionEngine.predict(state)
    return jsonify(result)

@app.route('/report', methods=['GET'])
def get_report():
    report_type = request.args.get('type', 'daily').lower()
    report_data = ReportGenerator.generate_report(report_type)
    return jsonify(report_data)

@app.route('/control', methods=['POST'])
def execute_control():
    payload = request.get_json(silent=True) or {}
    action = payload.get('action')
    value = payload.get('value')
    if not action:
        return jsonify({"status": "error", "message": "Action parameter is required"}), 400
    
    updated_state = sensor_engine.update_control(action, value)
    return jsonify({"status": "success", "state": updated_state})

@app.route('/api/alerts', methods=['GET'])
def get_alerts_api():
    return jsonify({
        "status": "success",
        "alerts": sensor_engine.alerts
    })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    print("====================================================")
    print(" AI Guardian for Textile Dyeing Plants Server Active")
    print(f" URL: http://0.0.0.0:{port}")
    print("====================================================")
    app.run(host='0.0.0.0', port=port, debug=False)
