# AI Guardian for Textile Dyeing Plants

> **An Intelligent IoT-Based Pollution Monitoring and Automated Control System**

AI Guardian is a modern, hackathon-level full-stack web application and embedded system interface designed to monitor, predict, and eliminate toxic effluent pollution from textile dyeing facilities before it enters natural ecosystems.

---

## 🌟 Key Features

- 📊 **Real-time IoT Telemetry Dashboard**: Live monitoring for pH, Temperature, TDS, Turbidity, Water Flow Rate, Water Level, and Hardware Relays with auto-refreshing Chart.js visualizations.
- 🧠 **AI Risk Prediction Engine**: Evaluates wastewater safety into **Safe Water**, **Moderate Pollution**, or **Critical Pollution** tiers with dynamic confidence percentages.
- 🎛️ **Hardware Actuator Control Panel**: Direct user and automated overrides for Water Pumps, Solenoid Valves, Acoustic Buzzers, and Emergency Shutdowns.
- 🚨 **Live Incident Alert Stream**: Severity-coded notification system logging chemical spikes and hardware trips.
- 📄 **Compliance Reporting Suite**: Generates downloadable audit logs for Daily, Weekly, and Monthly operations with print/PDF support.
- 🔌 **ESP32 Microcontroller Ready**: Built-in REST API endpoint (`POST /sensor-data`) for instant connection with physical hardware nodes.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.10+ & Flask Framework
- **Frontend**: HTML5, Vanilla CSS (Glassmorphism design system), JavaScript (ES6)
- **UI Frameworks**: Bootstrap 5, Font Awesome 6, AOS Animations
- **Data Visualization**: Chart.js
- **Hardware Integration**: ESP32, Analog pH, TDS, Turbidity, Hall-effect Flow, DS18B20 Temp, 4-Channel Relays, Solenoid Valve

---

## 📁 Directory Structure

```
AI_Guardian/
│
├── app.py                      # Primary Flask application server & routing
├── requirements.txt            # Python dependencies
├── models/
│   ├── sensor_engine.py        # IoT state manager, simulation tick & ESP32 ingestion
│   └── ai_model.py             # Pollution risk prediction & confidence scorer
├── utils/
│   └── report_generator.py     # Audit report formatter
│
├── static/
│   ├── css/
│   │   └── style.css           # Glassmorphism design system & CSS variables
│   ├── js/
│   │   ├── main.js             # Global navigation, status ticker & toasts
│   │   ├── dashboard.js        # Real-time Chart.js gauges & line charts
│   │   ├── control.js          # Hardware toggle handlers & REST API integration
│   │   ├── prediction.js       # AI metrics & parameter sensitivity visualizer
│   │   └── alerts.js           # Live notification feed filter & alert triggers
│   └── images/
│
├── templates/
│   ├── base.html               # Shared master layout, glass navbar & footer
│   ├── index.html              # Home page: Hero, overview, stats, workflow
│   ├── about.html              # Problem statement, AI solution, SDG alignment
│   ├── components.html         # Hardware cards with live connection statuses
│   ├── dashboard.html          # Live monitoring dashboard with 4 Chart.js charts
│   ├── prediction.html         # AI prediction & confidence breakdown
│   ├── alerts.html             # Categorized alert feed with action logs
│   ├── control.html            # Hardware control panel (Motor, Valve, Emergency)
│   ├── reports.html            # Analytics reporting suite with PDF export
│   ├── team.html               # Hackathon team profile cards
│   └── contact.html            # Interactive plant inquiry & contact form
│
└── README.md
```

---

## 🚀 How to Run Locally

### Prerequisites
- Python 3.8+ installed on your machine.

### Step-by-Step Launch

1. **Navigate to the Project Directory**:
   ```bash
   cd C:\Users\USER\.gemini\antigravity\scratch\AI_Guardian
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask Server**:
   ```bash
   python app.py
   ```

4. **Access the Application**:
   Open your browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

---

## 📡 Connecting Physical ESP32 Hardware

The system accepts JSON telemetry payloads from physical ESP32 microcontrollers via HTTP `POST` to `/sensor-data`.

### Example Payload
```json
{
  "ph": 7.2,
  "temperature": 31.0,
  "tds": 430,
  "turbidity": 8.0,
  "flow": 12.0,
  "waterLevel": 76,
  "motor": "ON",
  "valve": "OPEN"
}
```

---

## 🌿 UN SDG Alignment

- **SDG 6**: Clean Water and Sanitation
- **SDG 12**: Responsible Consumption and Production
- **SDG 14**: Life Below Water
