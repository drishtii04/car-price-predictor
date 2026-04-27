"""
Machine Learning Model for Used Vehicle Price Estimation
This module handles data preprocessing, model training, and predictions
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')


class CarPricePredictor:
    """
    A comprehensive class for training and predicting used car prices
    using multiple regression models
    """
    
    def __init__(self, data_path='data.csv'):
        """
        Initialize the predictor with data path
        
        Args:
            data_path (str): Path to the CSV file containing car data
        """
        self.data_path = data_path
        self.data = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.models = {}
        self.encoders = {}
        self.scaler = StandardScaler()
        self.feature_names = None
        
    def load_data(self):
        """Load and display basic information about the dataset"""
        print("\n" + "="*60)
        print("LOADING DATA")
        print("="*60)
        
        self.data = pd.read_csv(self.data_path)
        print(f"\n✓ Dataset loaded successfully!")
        print(f"  Shape: {self.data.shape}")
        print(f"  Columns: {list(self.data.columns)}")
        
        # Check for missing values
        missing_values = self.data.isnull().sum()
        if missing_values.sum() > 0:
            print(f"\n  Missing values detected:\n{missing_values[missing_values > 0]}")
        else:
            print("  No missing values found!")
        
        print(f"\nFirst few rows:\n{self.data.head()}")
        
        return self.data
    
    def exploratory_analysis(self):
        """
        Perform exploratory data analysis
        Display correlation matrix and basic statistics
        """
        print("\n" + "="*60)
        print("EXPLORATORY DATA ANALYSIS (EDA)")
        print("="*60)
        
        # Display statistics
        print("\nDataset Statistics:")
        print(self.data.describe())
        
        # Correlation matrix
        print("\nCorrelation Matrix:")
        correlation_matrix = self.data.corr(numeric_only=True)
        print(correlation_matrix)
        
        return correlation_matrix
    
    def preprocess_data(self):
        """
        Preprocess the data:
        1. Encode categorical variables
        2. Prepare features and target
        3. Split into train/test sets
        4. Scale the features
        """
        print("\n" + "="*60)
        print("DATA PREPROCESSING")
        print("="*60)
        
        data_encoded = self.data.copy()
        
        # Identify categorical columns
        categorical_cols = data_encoded.select_dtypes(include=['object']).columns
        print(f"\nCategorical columns found: {list(categorical_cols)}")
        
        # Label Encoding for categorical variables
        for col in categorical_cols:
            le = LabelEncoder()
            data_encoded[col] = le.fit_transform(data_encoded[col])
            self.encoders[col] = le
            print(f"  ✓ Encoded '{col}': {dict(zip(le.classes_, le.transform(le.classes_)))}")
        
        # Separate features and target
        X = data_encoded.drop('selling_price', axis=1)
        y = data_encoded['selling_price']
        
        self.feature_names = X.columns.tolist()
        print(f"\nFeatures used: {self.feature_names}")
        print(f"Target variable: selling_price")
        
        # Split into train and test sets (80-20 split)
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        print(f"\n  Training set size: {len(self.X_train)} samples")
        print(f"  Testing set size: {len(self.X_test)} samples")
        
        # Scale the features
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)
        print("  ✓ Features scaled using StandardScaler")
        
        return X, y
    
    def train_models(self):
        """Train three different regression models"""
        print("\n" + "="*60)
        print("MODEL TRAINING")
        print("="*60)
        
        # 1. Linear Regression
        print("\n[1/3] Training Linear Regression...")
        lr_model = LinearRegression()
        lr_model.fit(self.X_train, self.y_train)
        self.models['Linear Regression'] = lr_model
        print("      ✓ Linear Regression trained")
        
        # 2. Decision Tree Regressor
        print("\n[2/3] Training Decision Tree Regressor...")
        dt_model = DecisionTreeRegressor(random_state=42, max_depth=10)
        dt_model.fit(self.X_train, self.y_train)
        self.models['Decision Tree'] = dt_model
        print("      ✓ Decision Tree Regressor trained")
        
        # 3. Random Forest Regressor
        print("\n[3/3] Training Random Forest Regressor...")
        rf_model = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=15)
        rf_model.fit(self.X_train, self.y_train)
        self.models['Random Forest'] = rf_model
        print("      ✓ Random Forest Regressor trained")
        
        print("\n✓ All models trained successfully!")
    
    def evaluate_models(self):
        """
        Evaluate all trained models
        Compare using R² score and Mean Squared Error
        """
        print("\n" + "="*60)
        print("MODEL EVALUATION & PERFORMANCE COMPARISON")
        print("="*60)
        
        results = {}
        
        for model_name, model in self.models.items():
            # Make predictions
            y_pred_train = model.predict(self.X_train)
            y_pred_test = model.predict(self.X_test)
            
            # Calculate metrics
            r2_train = r2_score(self.y_train, y_pred_train)
            r2_test = r2_score(self.y_test, y_pred_test)
            mse_test = mean_squared_error(self.y_test, y_pred_test)
            rmse_test = np.sqrt(mse_test)
            mae_test = mean_absolute_error(self.y_test, y_pred_test)
            
            results[model_name] = {
                'R² (Train)': r2_train,
                'R² (Test)': r2_test,
                'MSE (Test)': mse_test,
                'RMSE (Test)': rmse_test,
                'MAE (Test)': mae_test
            }
            
            print(f"\n{model_name}:")
            print(f"  R² Score (Training): {r2_train:.4f}")
            print(f"  R² Score (Testing):  {r2_test:.4f}")
            print(f"  Mean Squared Error:  {mse_test:.4f}")
            print(f"  Root Mean Squared Error: {rmse_test:.4f}")
            print(f"  Mean Absolute Error: {mae_test:.4f}")
        
        # Find best model
        best_model = max(results.items(), key=lambda x: x[1]['R² (Test)'])
        print(f"\n{'='*60}")
        print(f"🏆 BEST MODEL: {best_model[0]} (R² = {best_model[1]['R² (Test)']:.4f})")
        print(f"{'='*60}")
        
        return results
    
    def display_feature_importance(self):
        """Display feature importance for tree-based models"""
        print("\n" + "="*60)
        print("FEATURE IMPORTANCE ANALYSIS")
        print("="*60)
        
        # Decision Tree Feature Importance
        dt_importance = self.models['Decision Tree'].feature_importances_
        print("\nDecision Tree Feature Importance:")
        for feat, importance in zip(self.feature_names, dt_importance):
            print(f"  {feat}: {importance:.4f} {'█' * int(importance * 50)}")
        
        # Random Forest Feature Importance
        rf_importance = self.models['Random Forest'].feature_importances_
        print("\nRandom Forest Feature Importance:")
        for feat, importance in zip(self.feature_names, rf_importance):
            print(f"  {feat}: {importance:.4f} {'█' * int(importance * 50)}")
        
        # Most important features
        top_features_rf = sorted(zip(self.feature_names, rf_importance), 
                                 key=lambda x: x[1], reverse=True)[:3]
        print("\nTop 3 Most Important Features (Random Forest):")
        for i, (feat, importance) in enumerate(top_features_rf, 1):
            print(f"  {i}. {feat}: {importance:.4f}")
    
    def predict_price(self, input_data):
        """
        Predict car price based on user input
        Uses the best performing model (Random Forest)
        
        Args:
            input_data (dict): Dictionary containing car features
            
        Returns:
            dict: Predictions from all models
        """
        # Create DataFrame from input
        input_df = pd.DataFrame([input_data])
        
        # Encode categorical variables
        for col in self.encoders.keys():
            if col in input_df.columns:
                input_df[col] = self.encoders[col].transform(input_df[col])
        
        # Scale features
        input_scaled = self.scaler.transform(input_df)
        
        # Make predictions
        predictions = {}
        for model_name, model in self.models.items():
            pred_price = model.predict(input_scaled)[0]
            predictions[model_name] = max(0, pred_price)  # Ensure non-negative price
        
        return predictions
    
    def get_prediction_details(self, year, present_price, kms_driven, 
                              fuel_type, seller_type, transmission, owner):
        """
        Get detailed prediction information for a car
        
        Returns formatted prediction data
        """
        input_data = {
            'year': year,
            'present_price': present_price,
            'kms_driven': kms_driven,
            'fuel_type': fuel_type,
            'seller_type': seller_type,
            'transmission': transmission,
            'owner': owner
        }
        
        predictions = self.predict_price(input_data)
        
        return {
            'input': input_data,
            'predictions': predictions,
            'best_prediction': predictions['Random Forest']
        }


# Example usage and testing
if __name__ == "__main__":
    print("\n" + "="*60)
    print("USED VEHICLE PRICE ESTIMATION PROJECT")
    print("Using Multivariate Feature Analysis")
    print("="*60)
    
    # Initialize predictor
    predictor = CarPricePredictor('data.csv')
    
    # Step 1: Load data
    predictor.load_data()
    
    # Step 2: Exploratory Analysis
    predictor.exploratory_analysis()
    
    # Step 3: Preprocess data
    predictor.preprocess_data()
    
    # Step 4: Train models
    predictor.train_models()
    
    # Step 5: Evaluate models
    predictor.evaluate_models()
    
    # Step 6: Feature importance
    predictor.display_feature_importance()
