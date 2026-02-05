/* ================================================
   JAVASCRIPT - CARBON FOOTPRINT CALCULATOR
   ================================================ */

// Document Ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('Carbon Footprint Calculator loaded');
    
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize form validation
    initializeFormValidation();
    
    // Add smooth scroll
    initializeSmoothScroll();
});

/**
 * Initialize Bootstrap Tooltips
 */
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Initialize Form Validation
 * Adds custom validation messages
 */
function initializeFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

/**
 * Initialize Smooth Scroll
 */
function initializeSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href !== '#' && document.querySelector(href)) {
                e.preventDefault();
                document.querySelector(href).scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
}

/**
 * Format large numbers with commas
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/**
 * Show loading spinner
 */
function showLoading() {
    const spinner = document.createElement('div');
    spinner.className = 'loading-spinner';
    return spinner;
}

/**
 * Get emission level badge color
 */
function getEmissionLevelColor(level) {
    const colors = {
        'low': '#28A745',
        'medium': '#FFC107',
        'high': '#DC3545'
    };
    return colors[level] || '#6C757D';
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.querySelector('.main-content').prepend(alertDiv);
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

/**
 * Calculate total emissions from form inputs
 */
function estimateEmissions() {
    const region = document.getElementById('region-select')?.value;
    const transportKm = parseFloat(document.querySelector('[name="transport_km"]')?.value || 0);
    const electricityUnits = parseFloat(document.querySelector('[name="electricity_units"]')?.value || 0);
    
    // Simple estimation logic
    let estimated = 0;
    estimated += transportKm * 52 * 0.1; // Transport
    estimated += electricityUnits * 52 * 0.75; // Electricity
    
    return estimated;
}

/**
 * Highlight form fields with errors
 */
function highlightErrors() {
    document.querySelectorAll('.is-invalid').forEach(field => {
        field.parentElement.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
}

/**
 * Format carbon emission value
 */
function formatEmission(value) {
    return value.toFixed(2) + ' kg CO₂';
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showAlert('Copied to clipboard!', 'success');
    }).catch(() => {
        showAlert('Failed to copy', 'danger');
    });
}

/**
 * Export calculation as CSV
 */
function exportAsCSV() {
    const calculations = document.querySelectorAll('table tbody tr');
    let csv = 'Date,Region,Total Emission,Level\n';
    
    calculations.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length >= 4) {
            csv += `${cells[0].textContent},${cells[1].textContent},${cells[2].textContent},${cells[3].textContent}\n`;
        }
    });
    
    downloadCSV(csv);
}

/**
 * Download CSV file
 */
function downloadCSV(csv) {
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `carbon-footprint-${new Date().getTime()}.csv`;
    a.click();
    window.URL.revokeObjectURL(url);
}

/**
 * Calculate reduction potential
 */
function calculateReductionPotential(currentEmission) {
    const reductionPercentage = 0.3; // 30% potential reduction
    return (currentEmission * reductionPercentage).toFixed(2);
}

/**
 * Generate random color
 */
function getRandomColor() {
    const colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#667eea'];
    return colors[Math.floor(Math.random() * colors.length)];
}

// Export functions for use in templates
window.CarbonCalculator = {
    formatNumber,
    showLoading,
    getEmissionLevelColor,
    showAlert,
    estimateEmissions,
    highlightErrors,
    formatEmission,
    copyToClipboard,
    exportAsCSV,
    calculateReductionPotential,
    getRandomColor
};
