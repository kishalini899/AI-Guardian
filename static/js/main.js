// Global Application Logic for AI Guardian

document.addEventListener('DOMContentLoaded', () => {
    // Initialize AOS Animation if loaded
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true,
            mirror: false
        });
    }

    // Start background status clock & ticker refresh
    updateClock();
    setInterval(updateClock, 1000);

    // Global periodic fetch for status ticker
    fetchGlobalStatus();
    setInterval(fetchGlobalStatus, 3000);
});

function updateClock() {
    const clockEl = document.getElementById('live-clock');
    if (clockEl) {
        const now = new Date();
        clockEl.textContent = now.toLocaleTimeString();
    }
}

function fetchGlobalStatus() {
    fetch('/sensor-data')
        .then(res => res.json())
        .then(data => {
            // Update global status ticker elements if present
            const statusBadge = document.getElementById('ticker-status-badge');
            const predText = document.getElementById('ticker-pred-text');
            const confText = document.getElementById('ticker-conf-text');

            if (statusBadge) {
                statusBadge.textContent = data.prediction;
                statusBadge.className = 'status-pill ' + 
                    (data.prediction === 'Safe Water' ? 'good' : (data.prediction === 'Moderate Pollution' ? 'warning' : 'danger'));
            }

            if (predText) predText.textContent = data.prediction;
            if (confText) confText.textContent = data.confidence;
        })
        .catch(err => console.debug('Global status update wait:', err));
}

// Global Toast helper
function showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type === 'danger' ? 'danger' : (type === 'warning' ? 'warning text-dark' : 'success')} border-0 show mb-2`;
    toast.role = 'alert';
    toast.setAttribute('aria-live', 'assertive');
    toast.setAttribute('aria-atomic', 'true');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body font-weight-bold">
                <i class="fas fa-${type === 'danger' ? 'exclamation-circle' : 'info-circle'} me-2"></i> ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
        </div>
    `;

    container.appendChild(toast);
    setTimeout(() => {
        toast.remove();
    }, 4000);
}
