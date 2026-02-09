"""
================================================================================
ITMO FLAT PRICE PREDICTION - WEB API (Sri Lanka Edition)
Modern Multi-Page Application
================================================================================
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from model import FlatPricePredictor
import json
import traceback

app = Flask(__name__)
CORS(app)

# Initialize the predictor
try:
    predictor = FlatPricePredictor(models_dir='models')
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    predictor = None


@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html')


@app.route('/predict')
def predict_page():
    """Render the prediction page"""
    districts = FlatPricePredictor.get_sri_lankan_districts()
    return render_template('predict.html', districts=districts)


@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for price prediction"""
    try:
        if predictor is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        data = request.get_json()
        
        required_fields = ['total_area', 'rooms_count', 'kitchen_area', 'bath_area', 
                          'floor', 'floor_max', 'year', 'ceil_height', 'sri_lankan_district',
                          'gas', 'hot_water', 'central_heating']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        result = predictor.predict(data)
        return jsonify(result)
        
    except Exception as e:
        print(f"Error in prediction: {e}")
        print(traceback.format_exc())
        return jsonify({'error': str(e)}), 500


@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    """API endpoint to get model performance metrics"""
    try:
        if predictor is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        metrics = predictor.get_model_performance()
        return jsonify(metrics)
        
    except Exception as e:
        print(f"Error getting metrics: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/districts', methods=['GET'])
def get_districts():
    """API endpoint to get supported Sri Lankan districts"""
    try:
        districts = FlatPricePredictor.get_sri_lankan_districts()
        return jsonify({'districts': districts})
        
    except Exception as e:
        print(f"Error getting districts: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': predictor is not None,
        'supported_currencies': ['RUB', 'LKR', 'USD'],
        'supported_districts_count': len(FlatPricePredictor.get_sri_lankan_districts())
    })


if __name__ == '__main__':
    print("\n" + "="*80)
    print("🏠 LANKA PROPERTY AI")
    print("="*80)
    print("\nModern Multi-Page Application")
    print("Multi-currency support: LKR, USD, RUB")
    print("\nStarting server...")
    print("Open: http://localhost:5000")
    print("="*80 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)