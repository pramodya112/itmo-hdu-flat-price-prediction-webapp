@echo off
echo ================================================================================
echo INSTALLING DEPENDENCIES FOR PYTHON 3.12
echo ================================================================================
echo.

echo Installing Flask...
python -m pip install Flask==3.0.0 Flask-CORS==4.0.0

echo.
echo Installing NumPy (Python 3.12 compatible)...
python -m pip install numpy

echo.
echo Installing Pandas...
python -m pip install pandas

echo.
echo Installing Scikit-learn...
python -m pip install scikit-learn

echo.
echo Installing XGBoost...
python -m pip install xgboost

echo.
echo Installing LightGBM...
python -m pip install lightgbm

echo.
echo Installing CatBoost...
python -m pip install catboost

echo.
echo Installing SciPy...
python -m pip install scipy

echo.
echo Installing Werkzeug...
python -m pip install werkzeug==3.0.1

echo.
echo ================================================================================
echo INSTALLATION COMPLETE!
echo ================================================================================
echo.
echo You can now run: python api.py
echo.
pause
