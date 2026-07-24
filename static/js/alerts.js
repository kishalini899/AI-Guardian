// Alerts & Notifications Feed Visualizer

document.addEventListener('DOMContentLoaded', () => {
    fetchAlerts();
    setInterval(fetchAlerts, 4000);
});

function fetchAlerts() {
    fetch('/alerts')
        .then(res => res.json())
        .then(data => {
            renderAlertsList(data.alerts);
        })
        .catch(err => console.error('Alerts fetch error:', err));
}

function renderAlertsList(alerts) {
    const listContainer = document.getElementById('alerts-container');
    if (!listContainer) return;

    if (!alerts || alerts.length === 0) {
        listContainer.innerHTML = '<div class="text-center text-muted py-4">No active system alerts at this time.</div>';
        return;
    }

    listContainer.innerHTML = alerts.map(a => {
        const borderClass = a.type === 'danger' ? 'border-danger' : (a.type === 'warning' ? 'border-warning' : 'border-info');
        const icon = a.type === 'danger' ? 'fa-exclamation-triangle text-danger' : (a.type === 'warning' ? 'fa-exclamation-circle text-warning' : 'fa-info-circle text-info');
        
        return `
            <div class="glass-card p-3 mb-3 border-start border-4 ${borderClass}">
                <div class="d-flex justify-content-between align-items-center mb-1">
                    <div class="fw-bold text-light d-flex align-items-center gap-2">
                        <i class="fas ${icon}"></i> ${a.title}
                    </div>
                    <span class="badge bg-dark text-muted font-monospace">${a.timestamp}</span>
                </div>
                <div class="text-muted small ps-4">${a.message}</div>
            </div>
        `;
    }).join('');
}
