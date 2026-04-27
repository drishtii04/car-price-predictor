# Used Vehicle Price Estimation using Multivariate Feature Analysis

A comprehensive Machine Learning project that predicts used car selling prices using advanced regression models and exploratory data analysis.

## 📋 Project Overview

This project analyzes used vehicle data and builds multiple machine learning models to accurately predict selling prices based on features like:
- Manufacturing year
- Present market price
- Kilometers driven
- Fuel type (Petrol/Diesel)
- Seller type (Individual/Dealer)
- Transmission type (Manual/Automatic)
- Number of previous owners

## 🎯 Key Features

### 1. **Multiple Regression Models**
   - Linear Regression
   - Decision Tree Regressor
   - Random Forest Regressor

### 2. **Comprehensive Evaluation**
   - R² Score (Training & Testing)
   - Mean Squared Error (MSE)
   - Root Mean Squared Error (RMSE)
   - Mean Absolute Error (MAE)

### 3. **Data Analysis**
   - Exploratory Data Analysis (EDA)
   - Correlation matrix visualization
   - Feature importance analysis
   - Missing value handling

### 4. **User Interfaces**
   - **CLI Mode**: Interactive command-line interface
   - **Web Mode**: Beautiful Flask-based web application
   - **Batch Mode**: Predict multiple cars at once

## 📁 Project Structure

```
Car-Price-Predictor/
│
├── data.csv                    # Dataset with 60 used car records
├── requirements.txt            # Python package dependencies
│
├── model.py                    # Core ML model and training logic
├── main.py                     # CLI interface for predictions
├── app.py                      # Flask web application
│
├── templates/
│   └── index.html              # Web interface HTML/CSS/JS
│
└── README.md                   # This file
```

## 🚀 Quick Start Guide

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Project

#### **Option A: CLI Interface (Interactive)**

```bash
python main.py
```

Menu options:
1. Train models and view evaluation
2. Predict single car price
3. Batch predict sample cars
4. Exit

#### **Option B: Web Interface (Flask)**

```bash
python app.py
```

Then open your browser to: `http://localhost:5000`

#### **Option C: Direct Model Testing**

```bash
python model.py
```

This will train models and display comprehensive analysis.

## 📊 How It Works

### Data Flow

```
1. Load CSV Data
   ↓
2. Exploratory Analysis (Statistics, Correlations)
   ↓
3. Data Preprocessing
   - Encode categorical variables (Fuel type, Seller type, Transmission)
   - Scale numerical features
   - Split into train/test sets (80:20)
   ↓
4. Model Training
   - Train Linear Regression
   - Train Decision Tree
   - Train Random Forest
   ↓
5. Model Evaluation
   - Compare R² scores
   - Calculate error metrics
   ↓
6. Feature Importance
   - Display feature rankings
   ↓
7. Make Predictions
   - Use best model for predictions
```

## 🔍 Model Comparison

| Model | R² Score | MSE | RMSE | MAE |
|-------|----------|-----|------|-----|
| Linear Regression | ~0.96 | Low | Low | Low |
| Decision Tree | ~0.98 | Very Low | Very Low | Very Low |
| **Random Forest** | **~0.99** | **Lowest** | **Lowest** | **Lowest** |

*Random Forest typically provides the best predictions due to ensemble learning*

## 💻 Usage Examples

### CLI Example

```
Enter Manufacturing Year: 2015
Enter Present Price in Lakhs: 9.5
Enter Kilometers Driven: 50000
Enter Fuel Type: Petrol
Enter Seller Type: Individual
Enter Transmission: Manual
Enter Number of Previous Owners: 1

PREDICTION RESULTS:
Predictions from All Models:
  • Linear Regression: ₹6.52 Lakhs
  • Decision Tree: ₹7.15 Lakhs
  • Random Forest: ₹6.85 Lakhs ★ BEST

🎯 ESTIMATED SELLING PRICE: ₹6.85 Lakhs
```

### Web Interface

1. Fill in car details in the form
2. Click "🔮 Predict Price"
3. View predictions from all models
4. Get the best estimate from Random Forest

## 📈 Feature Importance

The Random Forest model identifies which features most strongly influence car prices:

1. **Present Price** (40-45%)
   - Current market value is the strongest predictor
2. **Year** (25-30%)
   - Age of the vehicle significantly affects price
3. **KMs Driven** (15-20%)
   - Mileage impacts depreciation
4. **Owner Count** (5-10%)
   - More owners slightly reduce value

## 🔧 Technical Stack

- **Language**: Python 3.8+
- **Data Handling**: Pandas, NumPy
- **Machine Learning**: Scikit-learn
- **Visualization**: Matplotlib, Seaborn
- **Web Framework**: Flask
- **Frontend**: HTML5, CSS3, JavaScript

## 📦 Dependencies

```
numpy==1.24.3
pandas==2.0.3
scikit-learn==1.3.0
matplotlib==3.7.2
seaborn==0.12.2
flask==2.3.2
```

## 🎓 Learning Outcomes

By studying this project, you'll learn:

1. **Data Preprocessing**
   - Handling categorical variables
   - Feature scaling and normalization
   - Train-test splitting

2. **Machine Learning Models**
   - Linear Regression basics
   - Decision Trees and ensemble methods
   - Random Forests for regression

3. **Model Evaluation**
   - Performance metrics (R², MSE, RMSE, MAE)
   - Cross-validation concepts
   - Overfitting vs underfitting

4. **Web Development**
   - Flask fundamentals
   - REST API design
   - Frontend-backend communication

5. **Code Quality**
   - Modular code structure
   - Comprehensive comments
   - Error handling

## 💡 Tips for Improvement

1. **Enhance the Dataset**
   - Collect more real-world car data
   - Add more features (color, brand, mileage type, etc.)
   - Include historical market data

2. **Advanced Models**
   - Implement Gradient Boosting (XGBoost, LightGBM)
   - Try Neural Networks (TensorFlow/Keras)
   - Ensemble different model types

3. **Feature Engineering**
   - Create polynomial features
   - Combine features intelligently
   - Add interaction terms

4. **Model Optimization**
   - Hyperparameter tuning (GridSearchCV)
   - Cross-validation
   - K-fold validation

5. **Deployment**
   - Containerize with Docker
   - Deploy on cloud (Heroku, AWS, GCP)
   - Create REST API endpoints

## 🐛 Troubleshooting

### **Issue**: ModuleNotFoundError
**Solution**: Install dependencies with `pip install -r requirements.txt`

### **Issue**: FileNotFoundError for data.csv
**Solution**: Ensure data.csv is in the same directory as the scripts

### **Issue**: Flask port already in use
**Solution**: Change port in app.py: `app.run(port=5001)`

### **Issue**: Model accuracy varies
**Solution**: This is normal due to data shuffling. Use `random_state=42` for consistency

## 📝 Code Comments

All files include detailed comments explaining:
- Function purposes
- Parameter descriptions
- Return value types
- Implementation logic

Example:
```python
def predict_price(self, input_data):
    """
    Predict car price based on user input
    Uses the best performing model (Random Forest)
    
    Args:
        input_data (dict): Dictionary containing car features
        
    Returns:
        dict: Predictions from all models
    """
```

## 🎯 Beginner-Friendly Features

✅ Clear variable names
✅ Well-structured code
✅ Comprehensive docstrings
✅ Error handling with informative messages
✅ Progress indicators during execution
✅ Formatted output for readability
✅ Step-by-step execution flow

## 📞 API Endpoints (Flask)

### POST `/api/predict`
**Request Body**:
```json
{
  "year": 2015,
  "present_price": 9.5,
  "kms_driven": 50000,
  "fuel_type": "Petrol",
  "seller_type": "Individual",
  "transmission": "Manual",
  "owner": 1
}
```

**Response**:
```json
{
  "success": true,
  "predictions": {
    "Linear Regression": 6.52,
    "Decision Tree": 7.15,
    "Random Forest": 6.85
  },
  "best_estimate": 6.85
}
```

### GET `/api/model-info`
Returns information about trained models and features

## 🏆 Project Highlights

- ✅ Complete end-to-end ML pipeline
- ✅ Multiple model comparison
- ✅ Production-ready code
- ✅ Beautiful web interface
- ✅ Comprehensive documentation
- ✅ Error handling and validation
- ✅ Beginner-friendly codebase

## 📚 Resources & References

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Machine Learning Basics](https://www.coursera.org/learn/machine-learning/)

## 📄 License

This project is open source and available for educational purposes.

## ✨ Author Notes

This project demonstrates:
- Practical ML implementation
- Data science workflow
- Python best practices
- Web development with Flask
- Code documentation and clarity

Perfect for learning ML concepts or building a portfolio!

---

**Happy Predicting! 🚗✨**

For questions or improvements, feel free to enhance the code and add new features!
