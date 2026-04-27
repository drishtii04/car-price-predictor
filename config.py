"""
Configuration file for the Car Price Prediction project
Centralized settings for easy management
"""

# Data Configuration
DATA_FILE = 'data.csv'
TEST_SIZE = 0.2  # 20% for testing, 80% for training
RANDOM_STATE = 42  # For reproducibility

# Model Configuration
DECISION_TREE_MAX_DEPTH = 10
RANDOM_FOREST_N_ESTIMATORS = 100
RANDOM_FOREST_MAX_DEPTH = 15

# Flask Configuration
FLASK_HOST = 'localhost'
FLASK_PORT = 5000
FLASK_DEBUG = True

# Feature Names
FEATURES = [
    'year',
    'present_price',
    'kms_driven',
    'fuel_type',
    'seller_type',
    'transmission',
    'owner'
]

# Categorical Features
CATEGORICAL_FEATURES = ['fuel_type', 'seller_type', 'transmission']

# Numeric Features
NUMERIC_FEATURES = ['year', 'present_price', 'kms_driven', 'owner']

# Target Variable
TARGET = 'selling_price'

# Display Configuration
RESULTS_DECIMAL_PLACES = 2

# Error Messages
ERROR_MESSAGES = {
    'file_not_found': 'Data file not found. Ensure data.csv is in the project directory.',
    'invalid_input': 'Invalid input. Please check your data types.',
    'model_error': 'Error during model training or prediction.',
    'no_models': 'Models not trained. Please train models first.'
}

# Sample Test Data for Batch Prediction
SAMPLE_CARS = [
    {
        'year': 2018,
        'present_price': 12.5,
        'kms_driven': 30000,
        'fuel_type': 'Diesel',
        'seller_type': 'Individual',
        'transmission': 'Automatic',
        'owner': 1
    },
    {
        'year': 2015,
        'present_price': 8.5,
        'kms_driven': 50000,
        'fuel_type': 'Petrol',
        'seller_type': 'Dealer',
        'transmission': 'Manual',
        'owner': 1
    },
    {
        'year': 2010,
        'present_price': 3.5,
        'kms_driven': 120000,
        'fuel_type': 'Petrol',
        'seller_type': 'Individual',
        'transmission': 'Manual',
        'owner': 3
    },
    {
        'year': 2019,
        'present_price': 14.0,
        'kms_driven': 12000,
        'fuel_type': 'Petrol',
        'seller_type': 'Dealer',
        'transmission': 'Automatic',
        'owner': 1
    },
]
