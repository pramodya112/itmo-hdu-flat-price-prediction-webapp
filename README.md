# Lanka Property AI - Multi-Page Web Application

Modern property price prediction system with AI-powered estimates for Sri Lankan real estate market.

## 🎨 New UI Features

### Two-Page Design
1. **Home Page** (`/`)
   - Modern landing page with hero section
   - Feature highlights
   - Performance statistics
   - Call-to-action buttons

2. **Prediction Page** (`/predict`)
   - Split-screen layout (Form + Results)
   - Real-time price estimation
   - Multi-currency support (LKR, USD, RUB)
   - Individual model predictions

## 🚀 Quick Start

### Prerequisites
```bash
pip install flask flask-cors numpy pandas scikit-learn xgboost lightgbm catboost
```

### Project Structure
```
.
├── app.py                 # Flask application
├── model.py              # ML model predictor
├── templates/
│   ├── index.html        # Home page
│   └── predict.html      # Prediction page
└── models/               # Trained ML models
    ├── xgboost_model.pkl
    ├── lightgbm_model.pkl
    ├── catboost_model.pkl
    ├── scaler.pkl
    ├── encodings.json
    └── feature_names.json
```

### Running the Application

```bash
python app.py
```

Then open your browser to:
- Home: http://localhost:5000
- Prediction: http://localhost:5000/predict

## 🎯 Features

### UI/UX Improvements
- **Modern Gradient Design**: Purple to blue gradient background
- **Glassmorphism Effects**: Frosted glass cards with blur
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Split-Screen Results**: See form and results side-by-side
- **Smooth Animations**: Fade-in, slide-in effects
- **Currency Switcher**: Toggle between LKR, USD, RUB

### Functional Features
- Real-time price predictions
- 95% confidence intervals
- District-based pricing
- Multi-currency conversion
- Individual model breakdowns
- Model performance metrics

## 📊 API Endpoints

### GET `/`
Home page

### GET `/predict`
Prediction page with form

### POST `/api/predict`
Get price prediction
```json
{
  "total_area": 50,
  "rooms_count": 2,
  "kitchen_area": 10,
  "bath_area": 5,
  "floor": 5,
  "floor_max": 10,
  "year": 2015,
  "ceil_height": 2.8,
  "sri_lankan_district": "Colombo",
  "gas": "yes",
  "hot_water": "yes",
  "central_heating": "yes",
  "bath_count": 1,
  "extra_area": 0
}
```

### GET `/api/metrics`
Get model performance metrics

### GET `/api/districts`
Get list of supported districts

### GET `/health`
Health check endpoint

## 🎨 Design System

### Colors
- Primary: `#fbbf24` (Amber)
- Background: `linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%)`
- Glass Cards: `rgba(255, 255, 255, 0.1)` with backdrop blur

### Typography
- Font Family: 'Poppins', sans-serif
- Weights: 300, 400, 500, 600, 700, 800

### Responsive Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

## 🔧 Customization

### Changing Colors
Edit the gradient in the `<style>` section:
```css
background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
```

### Adding Districts
Update `DISTRICT_MAPPING` in `model.py`

### Exchange Rates
Update `EXCHANGE_RATES` in `model.py`

## 📱 Mobile Optimization

- Automatic single-column layout on mobile
- Touch-friendly buttons and inputs
- Auto-scroll to results after prediction
- Optimized font sizes

## 🎯 Performance Metrics

- R² Score: 98.91%
- MAPE: 2.37%
- Within ±10%: 92.7%

## 🔒 Security

- CORS enabled for API access
- Input validation on all fields
- Error handling for invalid inputs
- No data storage (privacy-focused)

## 📝 License

Educational project for ITMO University

## 🤝 Contributing

This is a student project. Feel free to fork and customize!

## 📧 Support

For issues or questions, please create an issue in the repository.

---

Made with ❤️ for Sri Lankan Real Estate Market
