# Lanka Property AI - Installation Guide

## 📁 Correct Folder Structure

Your project should look like this:

```
lanka_property_ai/
│
├── app.py                    # Main Flask application
├── model.py                  # Your existing model predictor
├── README.md                 # Documentation
│
├── templates/                # HTML templates folder
│   ├── index.html           # Home page
│   └── predict.html         # Prediction page
│
└── models/                   # Your trained models
    ├── xgboost_model.pkl
    ├── lightgbm_model.pkl
    ├── catboost_model.pkl
    ├── scaler.pkl
    ├── encodings.json
    ├── feature_names.json
    └── model_info.json
```

## 🚀 Installation Steps

### Step 1: Extract Files
Extract the `lanka_property_ai` folder to your desired location.

### Step 2: Copy Your Existing Files
Copy these files from your old project to the new folder:
- `model.py` → Place in `lanka_property_ai/`
- `models/` folder → Place in `lanka_property_ai/`

### Step 3: Verify Structure
Make sure your folder structure matches the one shown above. The `templates` folder MUST be in the same directory as `app.py`.

### Step 4: Install Dependencies
Open a terminal/command prompt in the `lanka_property_ai` folder and run:

```bash
pip install flask flask-cors numpy pandas scikit-learn xgboost lightgbm catboost
```

### Step 5: Run the Application

**Windows:**
```bash
python app.py
```

**Mac/Linux:**
```bash
python3 app.py
```

### Step 6: Open in Browser
Open your web browser and go to:
```
http://localhost:5000
```

## ❗ Common Issues and Fixes

### Issue 1: TemplateNotFound Error
**Error:** `jinja2.exceptions.TemplateNotFound: index.html`

**Fix:** Make sure the `templates` folder is in the SAME directory as `app.py`

```
✅ Correct:
lanka_property_ai/
├── app.py
└── templates/
    └── index.html

❌ Wrong:
lanka_property_ai/
├── app.py
Documents/
└── templates/
    └── index.html
```

### Issue 2: Model Not Found
**Error:** `Model not loaded` or file not found errors

**Fix:** Make sure the `models` folder is in the same directory as `app.py`

```
✅ Correct:
lanka_property_ai/
├── app.py
├── model.py
└── models/
    ├── xgboost_model.pkl
    └── ...
```

### Issue 3: Port Already in Use
**Error:** `Address already in use`

**Fix:** Either:
1. Close the other application using port 5000, OR
2. Change the port in `app.py` (last line):
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
   ```

### Issue 4: Module Not Found
**Error:** `ModuleNotFoundError: No module named 'flask'`

**Fix:** Install the required packages:
```bash
pip install flask flask-cors
```

## 🧪 Testing the Installation

### Test 1: Check if Flask is working
Run the app and look for this output:
```
✅ Model loaded successfully!

================================================================================
🏠 LANKA PROPERTY AI
================================================================================

Modern Multi-Page Application
Multi-currency support: LKR, USD, RUB

Starting server...
Open: http://localhost:5000
================================================================================

 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
```

### Test 2: Check the Home Page
1. Go to `http://localhost:5000`
2. You should see a purple gradient page with "Smart Property Valuation for Sri Lanka"

### Test 3: Check the Prediction Page
1. Go to `http://localhost:5000/predict`
2. You should see a form on the left and a results panel on the right

### Test 4: Make a Prediction
1. Fill in the form with test values
2. Click "Calculate Price Estimate"
3. You should see results appear on the right side

## 📝 Quick Start Example

1. Open terminal in `lanka_property_ai` folder
2. Run: `python app.py`
3. Open browser: `http://localhost:5000`
4. Click "Get Price Estimate"
5. Fill the form and submit

## 🔧 Troubleshooting Checklist

- [ ] Is `app.py` in the main folder?
- [ ] Is `templates` folder next to `app.py`?
- [ ] Are `index.html` and `predict.html` inside `templates` folder?
- [ ] Is `model.py` in the main folder?
- [ ] Is `models` folder with all `.pkl` files present?
- [ ] Are all Python packages installed?
- [ ] Is port 5000 available?

## 🆘 Still Having Issues?

If you're still getting the TemplateNotFound error:

1. Open Command Prompt/Terminal
2. Navigate to your project folder:
   ```bash
   cd path/to/lanka_property_ai
   ```

3. Check what's in the folder:
   ```bash
   # Windows
   dir
   
   # Mac/Linux
   ls -la
   ```

4. You should see:
   - app.py
   - model.py
   - templates (folder)
   - models (folder)

5. Check inside templates:
   ```bash
   # Windows
   dir templates
   
   # Mac/Linux
   ls templates
   ```

6. You should see:
   - index.html
   - predict.html

If the structure is different, reorganize the files to match the structure shown at the top of this document.

## 📞 Need Help?

Make sure your folder structure exactly matches the one shown at the beginning of this guide. 99% of template errors are due to incorrect folder placement.
