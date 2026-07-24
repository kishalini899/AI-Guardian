// Dashboard Real-Time Visualizations & Telemetry Engine

let phLineChart, tdsTurbidityChart, qualityPieChart, flowGaugeChart;
let historyTime = [];
let phHistory = [];
let tdsHistory = [];
let turbHistory = [];

document.addEventListener('DOMContentLoaded', () => {
    initCharts();
    fetchDashboardData();
    setInterval(fetchDashboardData, 2000);
});

function initCharts() {
    // 1. pH Trend Line Chart
    const ctxPh = document.getElementById('phLineChart')?.getContext('2d');
    if (ctxPh) {
        phLineChart = new Chart(ctxPh, {
            type: 'line',
            data: {
                labels: historyTime,
                datasets: [{
                    label: 'pH Level',
                    data: phHistory,
                    borderColor: '#00f5d4',
                    backgroundColor: 'rgba(0, 245, 212, 0.15)',
                    fill: true,
                    tension: 0.4,
                    borderWidth: 3,
                    pointRadius: 4,
                    pointBackgroundColor: '#00f5d4'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { labels: { color: '#f8fafc' } }
                },
                scales: {
                    x: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                    y: { min: 4, max: 11, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
                }
            }
        });
    }

    // 2. TDS & Turbidity Bar Chart
    const ctxTds = document.getElementById('tdsTurbidityChart')?.getContext('2d');
    if (ctxTds) {
        tdsTurbidityChart = new Chart(ctxTds, {
            type: 'bar',
            data: {
                labels: ['Current TDS (ppm)', 'Current Turbidity (NTU x10)'],
                datasets: [{
                    label: 'Pollution Parameters',
                    data: [430, 80],
                    backgroundColor: ['rgba(0, 180, 216, 0.75)', 'rgba(255, 183, 3, 0.75)'],
                    borderColor: ['#00b4d8', '#ffb703'],
                    borderWidth: 2,
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { ticks: { color: '#94a3b8' }, grid: { display: false } },
                    y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
                }
            }
        });
    }

    // 3. Quality Risk Pie Chart
    const ctxPie = document.getElementById('qualityPieChart')?.getContext('2d');
    if (ctxPie) {
        qualityPieChart = new Chart(ctxPie, {
            type: 'pie',
            data: {
                labels: ['Safe Limits', 'Heavy Metals / Dye', 'Organic Load'],
                datasets: [{
                    data: [70, 20, 10],
                    backgroundColor: ['#10b981', '#ff4d6d', '#ffb703'],
                    borderWidth: 2,
                    borderColor: '#0a192f'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'bottom', labels: { color: '#f8fafc', padding: 15 } }
                }
            }
        });
    }

    // 4. Water Level & Storage Gauge Chart
    const ctxGauge = document.getElementById('flowLevelGaugeChart')?.getContext('2d');
    if (ctxGauge) {
        flowGaugeChart = new Chart(ctxGauge, {
            type: 'doughnut',
            data: {
                labels: ['Water Level (%)', 'Remaining Capacity'],
                datasets: [{
                    data: [76, 24],
                    backgroundColor: ['#3a86ff', 'rgba(255,255,255,0.08)'],
                    borderWidth: 0,
                    circumference: 240,
                    rotation: 240
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '75%',
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }
}

function fetchDashboardData() {
    fetch('/sensor-data')
        .then(res => res.json())
        .then(data => {
            updateDashboardMetrics(data);
            updateChartsData(data);
        })
        .catch(err => console.error('Error polling dashboard data:', err));
}

function updateDashboardMetrics(data) {
    // Text values
    document.getElementById('val-ph').textContent = data.ph;
    document.getElementById('val-temp').textContent = `${data.temperature} °C`;
    document.getElementById('val-tds').textContent = `${data.tds} ppm`;
    document.getElementById('val-turbidity').textContent = `${data.turbidity} NTU`;
    document.getElementById('val-flow').textContent = `${data.flow} L/min`;
    document.getElementById('val-level').textContent = `${data.waterLevel}%`;
    
    // Status Badges
    const motorEl = document.getElementById('val-motor');
    if (motorEl) {
        motorEl.textContent = data.motor;
        motorEl.className = `status-pill ${data.motor === 'ON' ? 'active' : 'danger'}`;
    }

    const valveEl = document.getElementById('val-valve');
    if (valveEl) {
        valveEl.textContent = data.valve;
        valveEl.className = `status-pill ${data.valve === 'OPEN' ? 'good' : 'danger'}`;
    }

    const buzzerEl = document.getElementById('val-buzzer');
    if (buzzerEl) {
        buzzerEl.textContent = data.buzzer;
        buzzerEl.className = `status-pill ${data.buzzer === 'ON' ? 'danger' : 'good'}`;
    }

    const predEl = document.getElementById('val-prediction');
    if (predEl) {
        predEl.textContent = `${data.prediction} (${data.confidence})`;
        predEl.className = `status-pill ${data.prediction === 'Safe Water' ? 'good' : (data.prediction === 'Moderate Pollution' ? 'warning' : 'danger')}`;
    }

    const levelEl = document.getElementById('val-pollution-level');
    if (levelEl) {
        const levelText = data.prediction === 'Safe Water' ? 'LOW RISK' : (data.prediction === 'Moderate Pollution' ? 'MEDIUM RISK' : 'CRITICAL');
        levelEl.textContent = levelText;
        levelEl.className = `status-pill ${data.prediction === 'Safe Water' ? 'good' : (data.prediction === 'Moderate Pollution' ? 'warning' : 'danger')}`;
    }
}

function updateChartsData(data) {
    const nowStr = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
    
    if (phLineChart) {
        if (historyTime.length > 10) {
            historyTime.shift();
            phHistory.shift();
        }
        historyTime.push(nowStr);
        phHistory.push(data.ph);
        phLineChart.update();
    }

    if (tdsTurbidityChart) {
        tdsTurbidityChart.data.datasets[0].data = [data.tds, data.turbidity * 10];
        tdsTurbidityChart.update();
    }

    if (flowGaugeChart) {
        flowGaugeChart.data.datasets[0].data = [data.waterLevel, 100 - data.waterLevel];
        flowGaugeChart.update();
    }
}
