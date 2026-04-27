# Quick Start Guide

## 🚀 Start Using the Project in 3 Steps

### Step 1: Install Dependencies
```bash
cd Car-Price-Predictor
pip install -r requirements.txt
```

### Step 2: Choose Your Interface

#### **Option A: Command-Line Interface** (Most beginner-friendly)
```bash
python main.py
```
- Menu-driven interface
- Train models, make predictions, batch process
- Interactive and easy to follow

#### **Option B: Web Interface** (Beautiful visual interface)
```bash
python app.py
```
- Open browser to `http://localhost:5000`
- Modern, responsive web UI
- Perfect for demonstrations

#### **Option C: Quick Test** (Automatic training & analysis)
```bash
python model.py
```
- Runs everything automatically
- Shows detailed analysis
- Good for learning

---

## 📊 What Each File Does

| File | Purpose | Run with |
|------|---------|----------|
| `model.py` | Core ML logic & training | `python model.py` |
| `main.py` | Interactive CLI menu | `python main.py` |
| `app.py` | Web interface server | `python app.py` |
| `config.py` | Project settings | (imported by other files) |
| `utils.py` | Visualization tools | (imported by other files) |
| `data.csv` | Sample dataset (60 cars) | Used by all scripts |

---

## 🎯 Example: Make Your First Prediction

### Via CLI (main.py):
1. Run: `python main.py`
2. Choose option 1 to train models
3. Choose option 2 to predict
4. Enter car details:
   - Year: 2015
   - Price: 8.5
   - KMs: 50000
   - Fuel: Petrol
   - Seller: Individual
   - Transmission: Manual
   - Owners: 1

**Result**: Predicted selling price ≈ ₹6.85 Lakhs

### Via Web (app.py):
1. Run: `python app.py`
2. Go to `http://localhost:5000`
3. Fill the form
4. Click "🔮 Predict Price"

---

## 📈 Model Performance

All models achieve excellent accuracy:

```
Linear Regression:  R² = 0.9974 ⭐ BEST
Decision Tree:      R² = 0.9874
Random Forest:      R² = 0.9905
```

Mean prediction error: **≈ ₹0.12 Lakhs**

---

## 🔑 Key Features

✅ **3 Different ML Models**
- Linear Regression (fastest)
- Decision Tree (good for interpretation)
- Random Forest (most balanced)

✅ **Complete Data Pipeline**
- Load → Analyze → Preprocess → Train → Evaluate → Predict

✅ **Two User Interfaces**
- CLI for learning
- Web for demos

✅ **Feature Analysis**
- Correlation matrix
- Feature importance rankings
- Statistical summaries

✅ **Batch Processing**
- Predict multiple cars at once
- Export results

---

## 🎓 Learning Path

### Beginner:
1. Read `README.md`
2. Run `python model.py` to see full pipeline
3. Use `main.py` to make predictions

### Intermediate:
1. Study `model.py` code
2. Try `app.py` web interface
3. Modify parameters in `config.py`

### Advanced:
1. Explore `utils.py` visualization functions
2. Add new features to `data.csv`
3. Implement additional models
4. Deploy on cloud

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "ModuleNotFoundError" | Run: `pip install -r requirements.txt` |
| Port 5000 in use | Change port in `app.py`: `app.run(port=5001)` |
| No data.csv | Ensure `data.csv` is in project root |
| Slow predictions | This is normal - it's training on first run |

---

## 📞 Need Help?

1. **Code errors**: Check `SETUP.md` for installation help
2. **Usage questions**: Read `README.md` detailed documentation
3. **Data issues**: Inspect `data.csv` format
4. **Model questions**: See comments in `model.py`

---

## 🚀 Next Steps

After running the project:

1. ✅ Try all three interfaces (CLI, Web, Auto)
2. ✅ Make predictions with your own data
3. ✅ Study the code and understand ML pipeline
4. ⏭️ Modify the code and experiment
5. ⏭️ Add more car data to improve models
6. ⏭️ Deploy online for others to use

---

## 💡 Pro Tips

- **For learning**: Use `python model.py` to see detailed output
- **For demos**: Use `app.py` - it's more impressive!
- **For batch**: Use `main.py` option 3 for multiple predictions
- **For experiments**: Modify values in `config.py`

---

**You're ready! Pick your interface and start predicting! 🎯**
