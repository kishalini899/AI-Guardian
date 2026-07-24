import random
import time
from datetime import datetime

class SensorEngine:
    def __init__(self):
        # Initial dummy state as requested by prompt
        self.state = {
            "ph": 7.2,
            "temperature": 31.0,
            "tds": 430,
            "turbidity": 8.0,
            "flow": 12.0,
            "waterLevel": 76,
            "motor": "ON",
            "valve": "OPEN",
            "buzzer": "OFF",
            "prediction": "Moderate Pollution",
            "confidence": "95%",
            "monitoring": True,
            "emergency": False,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.alerts = [
            {
                "id": 1,
                "type": "warning",
                "title": "Moderate Turbidity Level",
                "message": "Turbidity reached 8.0 NTU. AI suggests monitoring filtration.",
                "timestamp": datetime.now().strftime("%H:%M:%S")
            },
            {
                "id": 2,
                "type": "info",
                "title": "System Active",
                "message": "ESP32 IoT node connected via WiFi. Automated valves ready.",
                "timestamp": datetime.now().strftime("%H:%M:%S")
            }
        ]
        self._alert_id_counter = 3

    def get_state(self):
        # Simulate slight dynamic fluctuation if monitoring is enabled
        if self.state["monitoring"] and not self.state["emergency"]:
            self._simulate_fluctuation()
        self.state["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return self.state

    def update_from_esp32(self, payload):
        """Accept real sensor telemetry from ESP32 POST request"""
        for key in ["ph", "temperature", "tds", "turbidity", "flow", "waterLevel"]:
            if key in payload:
                try:
                    self.state[key] = float(payload[key])
                except (ValueError, TypeError):
                    pass

        if "motor" in payload and payload["motor"] in ["ON", "OFF"]:
            self.state["motor"] = payload["motor"]
        if "valve" in payload and payload["valve"] in ["OPEN", "CLOSE"]:
            self.state["valve"] = payload["valve"]
            
        self.reevaluate_ai_and_alerts()
        return self.get_state()

    def _simulate_fluctuation(self):
        # Small random walk to bring life to charts
        self.state["ph"] = round(max(4.0, min(12.0, self.state["ph"] + random.uniform(-0.15, 0.15))), 2)
        self.state["temperature"] = round(max(20.0, min(50.0, self.state["temperature"] + random.uniform(-0.3, 0.3))), 1)
        self.state["tds"] = int(max(100, min(2000, self.state["tds"] + random.randint(-15, 15))))
        self.state["turbidity"] = round(max(1.0, min(50.0, self.state["turbidity"] + random.uniform(-0.4, 0.4))), 1)
        self.state["flow"] = round(max(0.0, min(30.0, self.state["flow"] + random.uniform(-0.5, 0.5))), 1)
        self.state["waterLevel"] = int(max(10, min(100, self.state["waterLevel"] + random.randint(-1, 1))))

        self.reevaluate_ai_and_alerts()

    def reevaluate_ai_and_alerts(self):
        ph = self.state["ph"]
        tds = self.state["tds"]
        turbidity = self.state["turbidity"]

        # Risk scoring heuristic simulating ML model outputs
        risk_score = 0
        if ph < 6.5 or ph > 8.5:
            risk_score += 35
        if tds > 500:
            risk_score += 35
        if turbidity > 10:
            risk_score += 30

        if risk_score < 30:
            self.state["prediction"] = "Safe Water"
            self.state["confidence"] = f"{round(92 + random.uniform(0, 5), 1)}%"
            self.state["buzzer"] = "OFF"
        elif risk_score < 70:
            self.state["prediction"] = "Moderate Pollution"
            self.state["confidence"] = f"{round(88 + random.uniform(0, 6), 1)}%"
            self.state["buzzer"] = "OFF"
        else:
            self.state["prediction"] = "Critical Pollution"
            self.state["confidence"] = f"{round(94 + random.uniform(0, 5), 1)}%"
            self.state["buzzer"] = "ON"
            self.state["valve"] = "CLOSE"  # Auto safety shutoff!

            # Trigger critical alert if not recently logged
            if not any(a["title"] == "Critical Pollution Alert" for a in self.alerts[:3]):
                self.add_alert(
                    "danger", 
                    "Critical Pollution Alert", 
                    f"Severe effluent detected! pH: {ph}, TDS: {tds}ppm, Turbidity: {turbidity}NTU. Valve closed automatically."
                )

    def add_alert(self, alert_type, title, message):
        alert = {
            "id": self._alert_id_counter,
            "type": alert_type,
            "title": title,
            "message": message,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self._alert_id_counter += 1
        self.alerts.insert(0, alert)
        if len(self.alerts) > 20:
            self.alerts.pop()

    def update_control(self, action, value=None):
        if action == "start_monitoring":
            self.state["monitoring"] = True
            self.add_alert("info", "Monitoring Started", "Continuous IoT telemetry monitoring resumed.")
        elif action == "stop_monitoring":
            self.state["monitoring"] = False
            self.add_alert("warning", "Monitoring Paused", "Continuous IoT telemetry monitoring paused by operator.")
        elif action == "motor":
            self.state["motor"] = "ON" if value else "OFF"
            self.add_alert("info", "Motor Status Changed", f"Water Pump turned {self.state['motor']}.")
        elif action == "valve":
            self.state["valve"] = "OPEN" if value else "CLOSE"
            self.add_alert("info", "Solenoid Valve Changed", f"Solenoid Valve set to {self.state['valve']}.")
        elif action == "emergency":
            self.state["emergency"] = True
            self.state["motor"] = "OFF"
            self.state["valve"] = "CLOSE"
            self.state["buzzer"] = "ON"
            self.state["monitoring"] = False
            self.add_alert("danger", "EMERGENCY SHUTDOWN", "Emergency kill switch activated! Pump OFF, Valve CLOSED, Alarm ON.")
        elif action == "reset":
            self.state["emergency"] = False
            self.state["buzzer"] = "OFF"
            self.state["motor"] = "ON"
            self.state["valve"] = "OPEN"
            self.state["monitoring"] = True
            self.state["ph"] = 7.2
            self.state["temperature"] = 31.0
            self.state["tds"] = 430
            self.state["turbidity"] = 8.0
            self.add_alert("info", "System Reset", "All system parameters and hardware locks restored to default safe state.")
        return self.get_state()

# Global Singleton instance
sensor_engine = SensorEngine()
