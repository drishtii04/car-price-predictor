# Setup & Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for version control)

## Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd Car-Price-Predictor
```

### Step 2: Create Virtual Environment (Recommended)

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

To verify installation:
```bash
pip list
```

You should see:
- numpy
- pandas
- scikit-learn
- matplotlib
- seaborn
- flask

### Step 4: Verify Setup

Test the installation by running a quick check:

```bash
python -c "import numpy, pandas, sklearn, matplotlib, seaborn, flask; print('All packages installed successfully!')"
```

## Running the Project

### Option 1: CLI Interface

```bash
python main.py
```

Follow the interactive menu:
1. Train models
2. Make predictions
3. Batch predict
4. Exit

### Option 2: Web Interface

```bash
python app.py
```

Open browser to: `http://localhost:5000`

### Option 3: Direct Model Testing

```bash
python model.py
```

This will automatically:
1. Load the data
2. Perform EDA
3. Train models
4. Show results

## Project Files Explained

| File | Purpose |
|------|---------|
| `data.csv` | Dataset with 60 used car records |
| `requirements.txt` | Python package dependencies |
| `model.py` | Core ML model and training logic |
| `main.py` | CLI interface |
| `app.py` | Flask web application |
| `config.py` | Configuration settings |
| `utils.py` | Visualization and utility functions |
| `templates/index.html` | Web interface |
| `README.md` | Project documentation |

## Troubleshooting

### Issue 1: "No module named 'sklearn'"

**Solution:**
```bash
pip install scikit-learn
```

### Issue 2: "No module named 'flask'"

**Solution:**
```bash
pip install flask
```

### Issue 3: Python version compatibility

**Check your Python version:**
```bash
python --version
```

**Upgrade if needed:**
```bash
python -m pip install --upgrade pip
```

### Issue 4: Permission denied (Linux/macOS)

**Make scripts executable:**
```bash
chmod +x model.py main.py app.py
```

### Issue 5: Port 5000 already in use

**Solution 1:** Use a different port in `app.py`:
```python
app.run(port=5001)
```

**Solution 2:** Kill the process using port 5000:
```bash
# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On macOS/Linux
lsof -i :5000
kill -9 <PID>
```

## Virtual Environment Quick Reference

### Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Deactivate Virtual Environment

```bash
deactivate
```

### Remove Virtual Environment

**Windows:**
```bash
rmdir /s venv
```

**macOS/Linux:**
```bash
rm -rf venv
```

## System Requirements

### Minimum:
- RAM: 2GB
- CPU: Dual-core
- Storage: 100MB free space

### Recommended:
- RAM: 4GB
- CPU: Quad-core
- Storage: 500MB free space

## Environment Details

### Tested On:
- Windows 10/11
- macOS 10.15+
- Ubuntu 20.04+
- Python 3.8, 3.9, 3.10, 3.11

### Package Versions:
- numpy: 1.24.3
- pandas: 2.0.3
- scikit-learn: 1.3.0
- matplotlib: 3.7.2
- seaborn: 0.12.2
- flask: 2.3.2

## Advanced Setup

### Using Conda (Alternative to pip)

```bash
# Create environment
conda create -n car-price python=3.9

# Activate environment
conda activate car-price

# Install packages
conda install numpy pandas scikit-learn matplotlib seaborn flask
```

### Using Docker

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t car-price-predictor .
docker run -p 5000:5000 car-price-predictor
```

## First Run Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed with `pip install -r requirements.txt`
- [ ] `data.csv` exists in project directory
- [ ] All Python files are in project root
- [ ] No error messages when importing packages
- [ ] Successfully run `python model.py`
- [ ] Web app works at `http://localhost:5000`

## Getting Started

1. Complete all installation steps above
2. Run `python main.py` for interactive mode
3. Follow on-screen prompts
4. Make your first prediction!

## Support Resources

- Python: https://www.python.org/
- Scikit-learn: https://scikit-learn.org/
- Flask: https://flask.palletsprojects.com/
- Pandas: https://pandas.pydata.org/
- NumPy: https://numpy.org/

## Next Steps

1. ✅ Set up environment
2. ✅ Run initial training
3. ✅ Make predictions
4. ⏭️ Explore the code
5. ⏭️ Modify and experiment
6. ⏭️ Deploy to production

---

**Happy coding! 🚀**
