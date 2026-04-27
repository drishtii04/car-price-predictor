"""
Main execution file for Used Vehicle Price Prediction System
This file provides an interactive interface for users to:
1. Train the models
2. Make price predictions
3. View model performance
"""

from model import CarPricePredictor
import sys


def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def train_and_evaluate():
    """Train all models and display comprehensive evaluation"""
    print_header("TRAINING AND EVALUATING MODELS")
    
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
    results = predictor.evaluate_models()
    
    # Step 6: Feature importance
    predictor.display_feature_importance()
    
    return predictor


def predict_single_car(predictor):
    """
    Interactive mode: Get user input and predict car price
    """
    print_header("PREDICT CAR SELLING PRICE")
    
    print("\nPlease enter the car details:")
    print("-" * 70)
    
    try:
        year = int(input("Enter Manufacturing Year (e.g., 2015): "))
        present_price = float(input("Enter Present Price in Lakhs (e.g., 9.5): "))
        kms_driven = int(input("Enter Kilometers Driven (e.g., 50000): "))
        
        print("\nFuel Type Options: Petrol, Diesel")
        fuel_type = input("Enter Fuel Type: ").strip().capitalize()
        
        print("Seller Type Options: Individual, Dealer")
        seller_type = input("Enter Seller Type: ").strip().capitalize()
        
        print("Transmission Options: Manual, Automatic")
        transmission = input("Enter Transmission: ").strip().capitalize()
        
        owner = int(input("Enter Number of Previous Owners (e.g., 1): "))
        
        # Get predictions
        result = predictor.get_prediction_details(
            year, present_price, kms_driven, 
            fuel_type, seller_type, transmission, owner
        )
        
        # Display results
        print("\n" + "-"*70)
        print("PREDICTION RESULTS:")
        print("-"*70)
        
        print("\nInput Car Details:")
        for key, value in result['input'].items():
            print(f"  • {key.replace('_', ' ').title()}: {value}")
        
        print("\nPredictions from All Models:")
        print("  " + "-"*40)
        for model_name, price in result['predictions'].items():
            marker = "★ BEST" if model_name == 'Random Forest' else ""
            print(f"  • {model_name}: ₹{price:.2f} Lakhs {marker}")
        
        print("\n" + "="*70)
        print(f"🎯 ESTIMATED SELLING PRICE: ₹{result['best_prediction']:.2f} Lakhs")
        print("="*70)
        
    except ValueError as e:
        print(f"\n❌ Error: Invalid input. Please enter correct data types.")
    except Exception as e:
        print(f"\n❌ Error during prediction: {str(e)}")


def predict_multiple_cars(predictor):
    """
    Predict prices for multiple cars in batch mode
    """
    print_header("BATCH PREDICTION MODE")
    
    # Sample cars for demonstration
    sample_cars = [
        {'year': 2018, 'present_price': 12.5, 'kms_driven': 30000, 
         'fuel_type': 'Diesel', 'seller_type': 'Individual', 'transmission': 'Automatic', 'owner': 1},
        {'year': 2015, 'present_price': 8.5, 'kms_driven': 50000, 
         'fuel_type': 'Petrol', 'seller_type': 'Dealer', 'transmission': 'Manual', 'owner': 1},
        {'year': 2010, 'present_price': 3.5, 'kms_driven': 120000, 
         'fuel_type': 'Petrol', 'seller_type': 'Individual', 'transmission': 'Manual', 'owner': 3},
        {'year': 2019, 'present_price': 14.0, 'kms_driven': 12000, 
         'fuel_type': 'Petrol', 'seller_type': 'Dealer', 'transmission': 'Automatic', 'owner': 1},
    ]
    
    print("\nPredicting prices for sample cars...\n")
    print(f"{'Year':<6} {'Price':<8} {'KMs':<10} {'Fuel':<8} {'Transmission':<12} {'Predicted Price':<15}")
    print("-"*70)
    
    for car in sample_cars:
        result = predictor.get_prediction_details(
            car['year'], car['present_price'], car['kms_driven'],
            car['fuel_type'], car['seller_type'], car['transmission'], car['owner']
        )
        predicted_price = result['best_prediction']
        print(f"{car['year']:<6} {car['present_price']:<8.1f} {car['kms_driven']:<10} "
              f"{car['fuel_type']:<8} {car['transmission']:<12} ₹{predicted_price:<14.2f} Lakhs")
    
    print("-"*70)


def display_menu():
    """Display main menu"""
    print_header("USED VEHICLE PRICE ESTIMATION SYSTEM")
    print("""
    1. Train Models & View Evaluation (First time only)
    2. Predict Single Car Price
    3. Batch Predict (Sample Cars)
    4. Exit
    """)


def main():
    """Main function - Interactive menu system"""
    predictor = None
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            predictor = train_and_evaluate()
            print("\n✓ Models trained successfully! You can now make predictions.")
        
        elif choice == '2':
            if predictor is None:
                print("\n⚠️  Please train models first (Option 1)")
            else:
                predict_single_car(predictor)
        
        elif choice == '3':
            if predictor is None:
                print("\n⚠️  Please train models first (Option 1)")
            else:
                predict_multiple_cars(predictor)
        
        elif choice == '4':
            print("\n👋 Thank you for using the Car Price Predictor!")
            print("="*70)
            sys.exit(0)
        
        else:
            print("\n❌ Invalid choice. Please select 1, 2, 3, or 4.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        sys.exit(1)
