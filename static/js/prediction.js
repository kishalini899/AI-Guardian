// AI Prediction Page Interactivity & Confidence Visualizer

document.addEventListener('DOMContentLoaded', () => {
    fetchPredictionData();
    setInterval(fetchPredictionData, 3000);
});

function fetchPredictionData() {
    fetch('/predict')
        .then(res => res.json())
        .then(data => {
            renderPredictionUI(data);
        })
        .catch(err => console.error('Prediction API Error:', err));
}

function renderPredictionUI(data) {
    const qualEl = document.getElementById('pred-overall-quality');
    const predTitle = document.getElementById('pred-class-title');
    const confVal = document.getElementById('pred-confidence-val');
    const confProgress = document.getElementById('pred-confidence-progress');
    const recText = document.getElementById('pred-recommendation');

    if (qualEl) {
        qualEl.textContent = data.overall_quality;
        qualEl.className = `status-pill ${data.badge_color}`;
    }

    if (predTitle) {
        predTitle.textContent = data.prediction;
    }

    if (confVal) {
        confVal.textContent = data.confidence;
    }

    if (confProgress) {
        confProgress.style.width = `${data.confidence_val}%`;
        confProgress.className = `progress-bar bg-${data.badge_color}`;
    }

    if (recText) {
        recText.textContent = data.recommendation;
    }

    // Render Feature Table
    const featureContainer = document.getElementById('pred-feature-rows');
    if (featureContainer && data.features) {
        featureContainer.innerHTML = data.features.map(f => `
            <tr>
                <td class="fw-semibold text-light">${f.parameter}</td>
                <td><span class="badge bg-dark border border-secondary">${f.value}</span></td>
                <td>${f.contribution}</td>
                <td><span class="status-pill ${f.status === 'Normal' ? 'good' : 'warning'}">${f.status}</span></td>
            </tr>
        `).join('');
    }
}
