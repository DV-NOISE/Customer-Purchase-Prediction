const API_URL = 'https://customer-purchase-prediction-d7lo.onrender.com/predict';

// Base defaults for all 17 features expected by the API
const baseFeatures = {
    "Administrative": 2,
    "Administrative_Duration": 30,
    "Informational": 1,
    "Informational_Duration": 10,
    "ProductRelated": 50,
    "ProductRelated_Duration": 1200,
    "BounceRates": 0.02,
    "ExitRates": 0.05,
    "PageValues": 10.5,
    "SpecialDay": 0,
    "Month_encoded": 7, // Defaulting to an average month
    "OperatingSystems": 2,
    "Browser": 2,
    "Region": 1,
    "TrafficType": 1,
    "VisitorType_encoded": 1,
    "Weekend": 0
};

// DOM Elements
const form = document.getElementById('prediction-form');
const inputs = form.querySelectorAll('input, select');
const gaugeFill = document.getElementById('gauge-fill');
const probValue = document.getElementById('prob-value');
const resultBadge = document.getElementById('result-badge');
const confidenceText = document.getElementById('confidence-text');

// Debounce function to limit API calls while sliding
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Update UI labels as sliders move
inputs.forEach(input => {
    if (input.type === 'range') {
        input.addEventListener('input', (e) => {
            document.getElementById(`val-${e.target.id}`).textContent = e.target.value;
        });
    }
});

// Fetch Prediction
const fetchPrediction = async () => {
    // Build payload combining base features with current form values
    const payload = { ...baseFeatures };
    
    inputs.forEach(input => {
        payload[input.id] = parseFloat(input.value);
    });

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error('API Request failed');
        }

        const data = await response.json();
        updateUI(data);

    } catch (error) {
        console.error("Error fetching prediction:", error);
        resultBadge.textContent = "API Disconnected";
        resultBadge.className = "result-badge";
    }
};

// Update the UI with prediction data
function updateUI(data) {
    const prob = data.purchase_probability;
    const isPurchase = data.will_purchase;
    
    // Update Gauge (Max offset is 125.6, Min is 0)
    const offset = 125.6 - (prob * 125.6);
    gaugeFill.style.strokeDashoffset = offset;
    
    // Update Colors based on probability
    if (isPurchase) {
        gaugeFill.style.stroke = 'var(--success)';
        resultBadge.className = 'result-badge success';
        resultBadge.textContent = 'Likely to Purchase';
    } else {
        gaugeFill.style.stroke = 'var(--danger)';
        resultBadge.className = 'result-badge danger';
        resultBadge.textContent = 'Unlikely to Purchase';
    }

    // Update Texts
    probValue.textContent = `${(prob * 100).toFixed(1)}%`;
    confidenceText.textContent = `Model Confidence: ${(data.confidence * 100).toFixed(1)}%`;
}

// Attach event listeners
const debouncedFetch = debounce(fetchPrediction, 300);

inputs.forEach(input => {
    input.addEventListener('input', debouncedFetch);
});

// Initial fetch on load
fetchPrediction();
