from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

MODEL_PATH = 'models/random_forest_tuned.pkl'
model = None


def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print(f"Model loaded from {MODEL_PATH}")
    else:
        print(f"Warning: {MODEL_PATH} not found. Run main.py first to train the model.")


def engineer_features(data):
    data['product_page_value'] = data['ProductRelated'] * data['PageValues']
    data['total_pages'] = (data['Administrative'] + data['Informational']
                           + data['ProductRelated'])
    data['total_duration'] = (data['Administrative_Duration']
                              + data['Informational_Duration']
                              + data['ProductRelated_Duration'])

    bounce_exit_sum = data['BounceRates'] + data['ExitRates']
    data['bounce_exit_ratio'] = np.where(
        bounce_exit_sum > 0, data['BounceRates'] / bounce_exit_sum, 0
    )
    data['page_value_per_product'] = np.where(
        data['ProductRelated'] > 0, data['PageValues'] / data['ProductRelated'], 0
    )
    data['duration_per_page'] = np.where(
        data['total_pages'] > 0, data['total_duration'] / data['total_pages'], 0
    )
    return data


FEATURE_COLS = [
    'Administrative', 'Administrative_Duration',
    'Informational', 'Informational_Duration',
    'ProductRelated', 'ProductRelated_Duration',
    'BounceRates', 'ExitRates', 'PageValues',
    'SpecialDay', 'Month_encoded', 'OperatingSystems',
    'Browser', 'Region', 'TrafficType',
    'VisitorType_encoded', 'Weekend',
    'product_page_value', 'total_pages', 'total_duration',
    'bounce_exit_ratio', 'page_value_per_product', 'duration_per_page'
]


@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Model not loaded. Run main.py first.'}), 500

    try:
        data = request.get_json()
        df = pd.DataFrame([data])
        df = engineer_features(df)
        X = df[FEATURE_COLS].fillna(0)

        prediction = model.predict(X)
        probability = model.predict_proba(X)[:, 1]

        return jsonify({
            'will_purchase': bool(prediction[0]),
            'purchase_probability': round(float(probability[0]), 4),
            'confidence': round(float(max(probability[0], 1 - probability[0])), 4)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })


@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'service': 'Customer Purchase Prediction API',
        'endpoints': {
            '/predict': 'POST: Send session features to get purchase prediction',
            '/health': 'GET: Check service health status'
        }
    })


if __name__ == '__main__':
    load_model()
    app.run(debug=True, host='0.0.0.0', port=5000)
