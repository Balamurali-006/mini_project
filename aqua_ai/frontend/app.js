/**
 * AQUA-AI Frontend JavaScript
 * Handles form submission, API calls, and result display
 */

// Get API base URL intelligently
const API_BASE = window.location.origin;

// DOM Elements
const form = document.getElementById('analysisForm');
const btnSample = document.getElementById('btnSample');
const btnReset = document.getElementById('btnReset');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultsContainer = document.getElementById('resultsContainer');
const resultsGrid = document.getElementById('resultsGrid');
const errorMessage = document.getElementById('errorMessage');

// Event Listeners
form.addEventListener('submit', handleAnalysis);
btnSample.addEventListener('click', loadSampleData);
btnReset.addEventListener('click', resetForm);

/**
 * Load sample data into form
 */
async function loadSampleData() {
    try {
        const response = await fetch(`${API_BASE}/api/sample-report`);
        const data = await response.json();
        
        const params = data.parameters;
        
        // Populate form fields
        document.getElementById('filterModel').value = data.filter_model;
        document.getElementById('chlorine').value = params.chlorine_reduction_pct || '';
        document.getElementById('leadPpb').value = params.lead_ppb || '';
        document.getElementById('leadReduction').value = params.lead_reduction_pct || '';
        document.getElementById('arsenicPpb').value = params.arsenic_ppb || '';
        document.getElementById('arsenicReduction').value = params.arsenic_reduction_pct || '';
        document.getElementById('cystLog').value = params.cyst_log_reduction || '';
        document.getElementById('turbidity').value = params.turbidity_ntu || '';
        document.getElementById('tasteOdor').value = params.taste_odor_reduction_pct || '';
        
        showSuccess('Sample data loaded! Click "Analyze" to test.');
    } catch (error) {
        showError('Failed to load sample data: ' + error.message);
    }
}

/**
 * Reset form to empty state
 */
function resetForm() {
    form.reset();
    resultsContainer.classList.remove('show');
    errorMessage.classList.remove('show');
}

/**
 * Handle form submission - analyze water quality
 */
async function handleAnalysis(e) {
    e.preventDefault();
    
    // Clear previous errors
    errorMessage.classList.remove('show');
    
    // Validate that at least some data is provided
    const filterModel = document.getElementById('filterModel').value;
    if (!filterModel) {
        showError('Please enter a filter model');
        return;
    }
    
    // Show loading
    loadingSpinner.classList.add('show');
    resultsContainer.classList.remove('show');
    
    try {
        // Collect form data
        const reportData = {
            filter_model: filterModel,
            chlorine_reduction_pct: parseFloatOrNull(document.getElementById('chlorine').value),
            lead_ppb: parseFloatOrNull(document.getElementById('leadPpb').value),
            lead_reduction_pct: parseFloatOrNull(document.getElementById('leadReduction').value),
            arsenic_ppb: parseFloatOrNull(document.getElementById('arsenicPpb').value),
            arsenic_reduction_pct: parseFloatOrNull(document.getElementById('arsenicReduction').value),
            cyst_log_reduction: parseFloatOrNull(document.getElementById('cystLog').value),
            turbidity_ntu: parseFloatOrNull(document.getElementById('turbidity').value),
            taste_odor_reduction_pct: parseFloatOrNull(document.getElementById('tasteOdor').value)
        };
        
        // Call API
        const response = await fetch(`${API_BASE}/api/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(reportData)
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Analysis failed');
        }
        
        const result = await response.json();
        
        // Display results
        displayResults(result);
        
    } catch (error) {
        showError('Analysis error: ' + error.message);
    } finally {
        loadingSpinner.classList.remove('show');
    }
}

/**
 * Display analysis results
 */
function displayResults(result) {
    // Determine status colors
    const nsf42Class = result.nsf_42_status === 'PASS' ? 'pass' : 'fail';
    const nsf53Class = result.nsf_53_status === 'PASS' ? 'pass' : 'fail';
    const riskClass = result.risk_level === 'Safe' ? 'pass' : 
                      result.risk_level === 'Moderate' ? 'moderate' : 'fail';
    
    // Determine trust score color
    let trustClass = 'fail';
    if (result.trust_score >= 80) trustClass = 'pass';
    else if (result.trust_score >= 60) trustClass = 'moderate';
    
    // Build results HTML
    const resultsHTML = `
        <div class="result-box ${nsf42Class}">
            <h3>NSF 42 Status</h3>
            <div class="value">${result.nsf_42_status}</div>
            <p style="color: #666; font-size: 0.9em;">Aesthetic Standards</p>
        </div>
        
        <div class="result-box ${nsf53Class}">
            <h3>NSF 53 Status</h3>
            <div class="value">${result.nsf_53_status}</div>
            <p style="color: #666; font-size: 0.9em;">Health Effects</p>
        </div>
        
        <div class="result-box ${riskClass}">
            <h3>Risk Level</h3>
            <div class="value">${result.risk_level}</div>
            <p style="color: #666; font-size: 0.9em;">Filter Condition</p>
        </div>
        
        <div class="result-box ${trustClass}">
            <h3>Trust Score</h3>
            <div class="value">${result.trust_score}/100</div>
            <div class="score-bar">
                <div class="score-bar-fill" style="width: ${result.trust_score}%"></div>
            </div>
            <p style="color: #666; font-size: 0.9em;">${result.trust_level}</p>
        </div>
    `;
    
    resultsGrid.innerHTML = resultsHTML;
    
    // Update explanation
    document.getElementById('explanationBox').textContent = result.explanation;
    
    // Update recommendation
    const recBox = document.getElementById('recommendationBox');
    let recClass = 'safe';
    if (result.trust_level === 'High' || result.trust_level === 'Very High') {
        recClass = 'safe';
    } else if (result.trust_level === 'Moderate') {
        recClass = 'moderate';
    } else {
        recClass = 'critical';
    }
    
    recBox.className = `recommendation-box ${recClass}`;
    recBox.innerHTML = `<strong>Recommendation:</strong> ${result.recommendation}`;
    
    // Show results
    resultsContainer.classList.add('show');
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = '❌ ' + message;
    errorMessage.classList.add('show');
}

/**
 * Show success message
 */
function showSuccess(message) {
    errorMessage.textContent = '✅ ' + message;
    errorMessage.classList.add('show');
}

/**
 * Parse float or return null
 */
function parseFloatOrNull(value) {
    if (!value || value === '') return null;
    const parsed = parseFloat(value);
    return isNaN(parsed) ? null : parsed;
}

/**
 * Check API health on page load
 */
window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_BASE}/api/health`);
        if (response.ok) {
            const health = await response.json();
            console.log('✅ API Connected:', health);
        }
    } catch (error) {
        console.error('⚠️ API Connection failed:', error);
        showError('Cannot connect to API. Make sure the backend is running on port 8000.');
    }
});
