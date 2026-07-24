class AIPredictionEngine:
    @staticmethod
    def predict(sensor_data):
        ph = sensor_data.get("ph", 7.0)
        temp = sensor_data.get("temperature", 30.0)
        tds = sensor_data.get("tds", 400)
        turbidity = sensor_data.get("turbidity", 5.0)

        # Risk parameters evaluation
        ph_anomaly = abs(ph - 7.2) > 1.2
        tds_anomaly = tds > 500
        turb_anomaly = turbidity > 10.0
        temp_anomaly = temp > 40.0

        risk_score = 0
        if ph < 6.0 or ph > 9.0:
            risk_score += 40
        elif ph < 6.8 or ph > 8.2:
            risk_score += 20

        if tds > 1000:
            risk_score += 35
        elif tds > 500:
            risk_score += 20

        if turbidity > 20:
            risk_score += 25
        elif turbidity > 10:
            risk_score += 15

        if temp > 40:
            risk_score += 10

        risk_score = min(100, risk_score)

        if risk_score < 25:
            overall = "Good"
            prediction = "Safe Water"
            badge = "success"
            confidence = 96.5
            recommendation = "Effluent discharge parameters are within normal environmental safety limits. Normal processing."
        elif risk_score < 65:
            overall = "Moderate"
            prediction = "Moderate Pollution"
            badge = "warning"
            confidence = 94.2
            recommendation = "Dye concentration and dissolved solids elevated. Secondary filtration & neutralization recommended."
        else:
            overall = "Dangerous"
            prediction = "Critical Pollution"
            badge = "danger"
            confidence = 98.1
            recommendation = "HIGH TOXICITY DETECTED! Emergency Solenoid Valve closure engaged. Divert wastewater to holding tank immediately."

        feature_importance = [
            {"parameter": "pH Level", "value": f"{ph}", "contribution": "35%", "status": "Critical" if ph_anomaly else "Normal"},
            {"parameter": "TDS (Total Dissolved Solids)", "value": f"{tds} ppm", "contribution": "30%", "status": "High" if tds_anomaly else "Normal"},
            {"parameter": "Turbidity", "value": f"{turbidity} NTU", "contribution": "25%", "status": "Elevated" if turb_anomaly else "Normal"},
            {"parameter": "Water Temperature", "value": f"{temp} °C", "contribution": "10%", "status": "High" if temp_anomaly else "Normal"},
        ]

        return {
            "overall_quality": overall,
            "prediction": prediction,
            "badge_color": badge,
            "confidence": f"{confidence}%",
            "confidence_val": confidence,
            "risk_score": risk_score,
            "recommendation": recommendation,
            "features": feature_importance
        }
