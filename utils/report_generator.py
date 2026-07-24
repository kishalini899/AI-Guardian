from datetime import datetime, timedelta

class ReportGenerator:
    @staticmethod
    def generate_report(report_type):
        now = datetime.now()
        
        if report_type == "daily":
            title = f"Daily Environmental & Effluent Monitoring Report - {now.strftime('%B %d, %Y')}"
            timeframe = "Past 24 Hours"
            metrics = {
                "avg_ph": 7.35,
                "avg_temp": 30.8,
                "avg_tds": 445,
                "avg_turbidity": 7.9,
                "total_flow_volume": "14,250 Liters",
                "critical_events": 2,
                "compliance_score": "96.4%"
            }
            logs = [
                {"time": "08:15 AM", "parameter": "pH Spike", "reading": "8.7 pH", "action": "Automatic acid dosing triggered"},
                {"time": "12:40 PM", "parameter": "High Turbidity", "reading": "14.2 NTU", "action": "Coagulant pump speed adjusted"},
                {"time": "04:10 PM", "parameter": "TDS Alert", "reading": "520 ppm", "action": "Secondary RO bypass valve opened"},
                {"time": "07:30 PM", "parameter": "Normal Operations", "reading": "7.2 pH", "action": "Standard discharge path active"}
            ]
        elif report_type == "weekly":
            title = f"Weekly Textile Dyeing Pollution Assessment ({ (now - timedelta(days=7)).strftime('%b %d') } - { now.strftime('%b %d, %Y') })"
            timeframe = "Past 7 Days"
            metrics = {
                "avg_ph": 7.28,
                "avg_temp": 31.2,
                "avg_tds": 460,
                "avg_turbidity": 8.4,
                "total_flow_volume": "98,700 Liters",
                "critical_events": 5,
                "compliance_score": "94.8%"
            }
            logs = [
                {"time": "Monday", "parameter": "Batch Dye Discharge", "reading": "TDS 680 ppm", "action": "Auto containment tank routed"},
                {"time": "Wednesday", "parameter": "Valve Servicing", "reading": "Manual Override", "action": "Solenoid self-diagnostic pass"},
                {"time": "Friday", "parameter": "Peak Turbidity", "reading": "18.5 NTU", "action": "Buzzer alert & emergency valve shut"},
                {"time": "Sunday", "parameter": "Weekly Calibration", "reading": "All Sensors", "action": "pH & TDS re-calibrated zero-drift"}
            ]
        else:
            title = f"Monthly Environmental Compliance & AI Performance Log ({ now.strftime('%B %Y') })"
            timeframe = "Past 30 Days"
            metrics = {
                "avg_ph": 7.30,
                "avg_temp": 30.5,
                "avg_tds": 438,
                "avg_turbidity": 7.6,
                "total_flow_volume": "420,500 Liters",
                "critical_events": 12,
                "compliance_score": "97.1%"
            }
            logs = [
                {"time": "Week 1", "parameter": "High Flow Rate", "reading": "24 L/min", "action": "Pump throttling engaged"},
                {"time": "Week 2", "parameter": "Acidic Effluent", "reading": "pH 5.4", "action": "Automatic caustic buffer injection"},
                {"time": "Week 3", "parameter": "AI Confidence Audit", "reading": "96.8% Accuracy", "action": "Random Forest model weights updated"},
                {"time": "Week 4", "parameter": "Zero Discharge Target", "reading": "98% Water Recycled", "action": "Effluent recycling pipeline active"}
            ]

        return {
            "title": title,
            "timeframe": timeframe,
            "generated_at": now.strftime("%Y-%m-%d %H:%M:%S"),
            "metrics": metrics,
            "logs": logs
        }
