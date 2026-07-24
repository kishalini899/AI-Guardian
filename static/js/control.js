// Control Panel API Interactivity

document.addEventListener('DOMContentLoaded', () => {
    fetchControlState();

    // Toggle Switches
    document.getElementById('switch-monitoring')?.addEventListener('change', (e) => {
        sendControlAction(e.target.checked ? 'start_monitoring' : 'stop_monitoring');
    });

    document.getElementById('switch-motor')?.addEventListener('change', (e) => {
        sendControlAction('motor', e.target.checked);
    });

    document.getElementById('switch-valve')?.addEventListener('change', (e) => {
        sendControlAction('valve', e.target.checked);
    });

    // Buttons
    document.getElementById('btn-emergency-shutdown')?.addEventListener('click', () => {
        if (confirm('WARNING: Are you sure you want to execute EMERGENCY SHUTDOWN? This will close valves and trigger alarm.')) {
            sendControlAction('emergency');
        }
    });

    document.getElementById('btn-system-reset')?.addEventListener('click', () => {
        sendControlAction('reset');
    });
});

function fetchControlState() {
    fetch('/sensor-data')
        .then(res => res.json())
        .then(data => {
            const monSwitch = document.getElementById('switch-monitoring');
            const motorSwitch = document.getElementById('switch-motor');
            const valveSwitch = document.getElementById('switch-valve');

            if (monSwitch) monSwitch.checked = data.monitoring;
            if (motorSwitch) motorSwitch.checked = (data.motor === 'ON');
            if (valveSwitch) valveSwitch.checked = (data.valve === 'OPEN');

            updateHardwareIndicators(data);
        })
        .catch(err => console.error('Error getting control state:', err));
}

function sendControlAction(action, value = null) {
    fetch('/control', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action, value })
    })
    .then(res => res.json())
    .then(resData => {
        if (resData.status === 'success') {
            showToast(`Control command executed: ${action.toUpperCase()}`, 'success');
            fetchControlState();
        } else {
            showToast(`Command failed: ${resData.message}`, 'danger');
        }
    })
    .catch(err => {
        showToast('Error communicating with hardware controller', 'danger');
        console.error(err);
    });
}

function updateHardwareIndicators(state) {
    const motorStatus = document.getElementById('control-motor-status');
    const valveStatus = document.getElementById('control-valve-status');
    const systemStatus = document.getElementById('control-system-status');

    if (motorStatus) {
        motorStatus.textContent = state.motor;
        motorStatus.className = `status-pill ${state.motor === 'ON' ? 'active' : 'danger'}`;
    }

    if (valveStatus) {
        valveStatus.textContent = state.valve;
        valveStatus.className = `status-pill ${state.valve === 'OPEN' ? 'good' : 'danger'}`;
    }

    if (systemStatus) {
        systemStatus.textContent = state.emergency ? 'EMERGENCY LOCK' : (state.monitoring ? 'MONITORING ACTIVE' : 'PAUSED');
        systemStatus.className = `status-pill ${state.emergency ? 'danger' : (state.monitoring ? 'good' : 'warning')}`;
    }
}
