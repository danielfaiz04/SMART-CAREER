// Main JS
document.addEventListener('DOMContentLoaded', () => {
    console.log('SMART CAREER Loaded');

    // Add some simple animation to alerts
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 3000);
    });
});
