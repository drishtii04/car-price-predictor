"""
Flask Web Application for Car Price Prediction
Provides a web interface for users to predict car prices
Run: python app.py
Access: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from model import CarPricePredictor
import json
import os


app = Flask(__name__)
app.config['SECRET_KEY'] = 'car_price_secret_key'

# Global predictor instance
predictor = None


def initialize_predictor():
    """Initialize the predictor model if not already done"""
    global predictor
    if predictor is None:
        print("Initializing ML model...")
        predictor = CarPricePredictor('data.csv')
        predictor.load_data()
        predictor.preprocess_data()
        predictor.train_models()
        print("✓ Model initialized successfully!")


@app.route('/')
def home():
    """Home page"""
    return render_template('index.html')


@app.route('/api/predict', methods=['POST'])
def predict():
    """
    API endpoint for making predictions
    Expects JSON data with car features
    """
    try:
        data = request.get_json()
        
        # Validate input
        required_fields = ['year', 'present_price', 'kms_driven', 
                         'fuel_type', 'seller_type', 'transmission', 'owner']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Convert to appropriate types
        input_data = {
            'year': int(data['year']),
            'present_price': float(data['present_price']),
            'kms_driven': int(data['kms_driven']),
            'fuel_type': str(data['fuel_type']).strip().capitalize(),
            'seller_type': str(data['seller_type']).strip().capitalize(),
            'transmission': str(data['transmission']).strip().capitalize(),
            'owner': int(data['owner'])
        }
        
        # Get predictions
        predictions = predictor.predict_price(input_data)
        
        return jsonify({
            'success': True,
            'predictions': {k: round(v, 2) for k, v in predictions.items()},
            'best_estimate': round(predictions['Random Forest'], 2),
            'input_data': input_data
        })
    
    except ValueError as e:
        return jsonify({'error': f'Invalid input value: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'}), 500


@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Get information about trained models"""
    if predictor is None:
        return jsonify({'error': 'Models not initialized'}), 500
    
    return jsonify({
        'features': predictor.feature_names,
        'models': list(predictor.models.keys()),
        'training_samples': len(predictor.X_train) if predictor.X_train is not None else 0,
        'testing_samples': len(predictor.X_test) if predictor.X_test is not None else 0
    })


if __name__ == '__main__':
    # Check if running in production or development
    initialize_predictor()
    
    print("\n" + "="*70)
    print("  FLASK WEB APPLICATION - CAR PRICE PREDICTOR")
    print("="*70)
    print("\n✓ Starting Flask server...")
    print("  Access the application at: http://localhost:5000")
    print("  Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='localhost', port=5000)
