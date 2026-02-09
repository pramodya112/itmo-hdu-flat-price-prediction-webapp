"""
Quick Install Script for Python 3.12
Run this to install all dependencies
"""

import subprocess
import sys

def install():
    print("="*80)
    print("INSTALLING PACKAGES FOR PYTHON 3.12")
    print("="*80)
    print(f"\nPython version: {sys.version}")
    print("\nThis will take a few minutes...\n")
    
    # Install packages one by one with Python 3.12 compatible versions
    packages = [
        "Flask==3.0.0",
        "Flask-CORS==4.0.0",
        "numpy",  # Latest version for Python 3.12
        "pandas",  # Latest version for Python 3.12
        "scikit-learn",
        "xgboost",
        "lightgbm",
        "catboost",
        "scipy",
        "werkzeug==3.0.1"
    ]
    
    for package in packages:
        print(f"\n📦 Installing {package}...")
        try:
            subprocess.check_call([
                sys.executable, 
                "-m", 
                "pip", 
                "install", 
                package, 
                "--upgrade"
            ])
            print(f"   ✅ {package} installed!")
        except Exception as e:
            print(f"   ❌ Failed to install {package}")
            print(f"   Error: {e}")
    
    print("\n" + "="*80)
    print("✅ INSTALLATION COMPLETE!")
    print("="*80)
    print("\nRun the app with: python api.py")

if __name__ == "__main__":
    install()
