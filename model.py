"""
================================================================================
ITMO FLAT PRICE PREDICTION - MODEL MODULE (Sri Lanka Edition)
Author: Your Name
Description: Model loading and prediction module with LKR and USD support
================================================================================
"""

import numpy as np
import pandas as pd
import pickle
import json
import os
from sklearn.preprocessing import StandardScaler


class FlatPricePredictor:
    """
    Production-ready flat price predictor using ensemble of gradient boosting models
    With multi-currency support (RUB, LKR, USD)
    """
    
    # Exchange rates (as of Feb 2026 - update these with current rates)
    EXCHANGE_RATES = {
        'RUB_TO_LKR': 3.45,  # 1 Russian Ruble = 3.45 Sri Lankan Rupees
        'RUB_TO_USD': 0.011,  # 1 Russian Ruble = 0.011 USD
        'LKR_TO_USD': 0.0032  # 1 Sri Lankan Rupee = 0.0032 USD
    }
    
    # District mapping: Sri Lankan districts to Russian equivalents for model compatibility
    DISTRICT_MAPPING = {
        # Colombo Districts
        'Colombo': 'Centralnyj',
        'Dehiwala-Mount Lavinia': 'Petrogradskij',
        'Moratuwa': 'Moskovskij',
        'Sri Jayawardenepura Kotte': 'Centralnyj',
        
        # Western Province
        'Gampaha': 'Nevskij',
        'Negombo': 'Kirovskij',
        'Kalutara': 'Vyborgskij',
        'Panadura': 'Frunzenskij',
        
        # Other Major Cities
        'Kandy': 'Moskovskij',
        'Galle': 'Petrogradskij',
        'Jaffna': 'Nevskij',
        'Batticaloa': 'Kirovskij',
        'Trincomalee': 'Vyborgskij',
        'Anuradhapura': 'Frunzenskij',
        'Kurunegala': 'Nevskij',
        'Ratnapura': 'Kirovskij'
    }
    
    def __init__(self, models_dir='models'):
        """
        Initialize the predictor by loading all trained models and artifacts
        
        Args:
            models_dir (str): Directory containing saved models and artifacts
        """
        self.models_dir = models_dir
        self.models = {}
        self.scaler = None
        self.encodings = {}
        self.feature_names = []
        self.model_info = {}
        
        self._load_artifacts()
    
    def _load_artifacts(self):
        """Load all saved models and preprocessing artifacts"""
        print(f"Loading models from {self.models_dir}...")
        
        # Load models
        model_files = {
            'XGBoost': 'xgboost_model.pkl',
            'LightGBM': 'lightgbm_model.pkl',
            'CatBoost': 'catboost_model.pkl'
        }
        
        for name, filename in model_files.items():
            filepath = os.path.join(self.models_dir, filename)
            if os.path.exists(filepath):
                with open(filepath, 'rb') as f:
                    self.models[name] = pickle.load(f)
                print(f"  ✓ Loaded {name}")
            else:
                print(f"  ✗ Warning: {filename} not found")
        
        # Load scaler
        scaler_path = os.path.join(self.models_dir, 'scaler.pkl')
        if os.path.exists(scaler_path):
            with open(scaler_path, 'rb') as f:
                self.scaler = pickle.load(f)
            print(f"  ✓ Loaded scaler")
        
        # Load encodings
        encodings_path = os.path.join(self.models_dir, 'encodings.json')
        if os.path.exists(encodings_path):
            with open(encodings_path, 'r') as f:
                self.encodings = json.load(f)
            print(f"  ✓ Loaded encodings")
        
        # Load feature names
        features_path = os.path.join(self.models_dir, 'feature_names.json')
        if os.path.exists(features_path):
            with open(features_path, 'r') as f:
                self.feature_names = json.load(f)
            print(f"  ✓ Loaded feature names ({len(self.feature_names)} features)")
        
        # Load model info
        info_path = os.path.join(self.models_dir, 'model_info.json')
        if os.path.exists(info_path):
            with open(info_path, 'r') as f:
                self.model_info = json.load(f)
            print(f"  ✓ Loaded model info")
        
        print("All artifacts loaded successfully!\n")
    
    def map_sri_lankan_district(self, sri_lankan_district):
        """
        Map Sri Lankan district to Russian district for model compatibility
        
        Args:
            sri_lankan_district (str): Sri Lankan district name
            
        Returns:
            str: Mapped Russian district name
        """
        return self.DISTRICT_MAPPING.get(sri_lankan_district, 'Centralnyj')
    
    def convert_currency(self, amount_rub, target_currency='LKR'):
        """
        Convert RUB to target currency
        
        Args:
            amount_rub (float): Amount in Russian Rubles
            target_currency (str): Target currency ('LKR' or 'USD')
            
        Returns:
            float: Converted amount
        """
        if target_currency == 'LKR':
            return amount_rub * self.EXCHANGE_RATES['RUB_TO_LKR']
        elif target_currency == 'USD':
            return amount_rub * self.EXCHANGE_RATES['RUB_TO_USD']
        else:
            return amount_rub
    
    def create_features(self, input_data):
        """
        Create engineered features from raw input data
        
        Args:
            input_data (dict): Dictionary containing raw features
            
        Returns:
            pd.DataFrame: DataFrame with engineered features
        """
        # Convert to DataFrame if dictionary
        if isinstance(input_data, dict):
            df = pd.DataFrame([input_data])
        else:
            df = input_data.copy()
        
        # Clip outliers in raw features
        df['total_area'] = df['total_area'].clip(10, 500)
        df['kitchen_area'] = df['kitchen_area'].clip(0, 100)
        df['bath_area'] = df['bath_area'].clip(0, 50)
        df['extra_area'] = df['extra_area'].clip(0, 100)
        
        # === AREA FEATURES ===
        df['living_area'] = (df['total_area'] - df['kitchen_area'] - df['bath_area']).clip(0, 500)
        df['usable_area'] = df['total_area'] + df['extra_area']
        
        # Area ratios
        df['kitchen_ratio'] = (df['kitchen_area'] / (df['total_area'] + 0.1)).clip(0, 1)
        df['bath_ratio'] = (df['bath_area'] / (df['total_area'] + 0.1)).clip(0, 1)
        df['living_ratio'] = (df['living_area'] / (df['total_area'] + 0.1)).clip(0, 1)
        df['extra_ratio'] = (df['extra_area'] / (df['total_area'] + 0.1)).clip(0, 1)
        
        # Per-room metrics
        df['area_per_room'] = df['total_area'] / (df['rooms_count'] + 1)
        df['living_per_room'] = df['living_area'] / (df['rooms_count'] + 1)
        
        # === BUILDING AGE FEATURES ===
        current_year = 2025
        df['building_age'] = (current_year - df['year']).clip(0, 200)
        df['age_squared'] = df['building_age'] ** 2
        df['age_log'] = np.log1p(df['building_age'])
        
        # Age categories
        df['is_new_build'] = (df['building_age'] <= 3).astype(int)
        df['is_modern'] = (df['building_age'].between(4, 15)).astype(int)
        df['is_old'] = (df['building_age'].between(16, 35)).astype(int)
        df['is_very_old'] = (df['building_age'] > 35).astype(int)
        
        # === FLOOR FEATURES ===
        df['floor_ratio'] = df['floor'] / (df['floor_max'] + 1)
        df['floor_from_top'] = df['floor_max'] - df['floor']
        
        df['is_ground_floor'] = (df['floor'] == 1).astype(int)
        df['is_top_floor'] = (df['floor'] == df['floor_max']).astype(int)
        df['is_penthouse'] = ((df['floor'] == df['floor_max']) & (df['floor_max'] >= 15)).astype(int)
        df['is_good_floor'] = ((df['floor'] >= 3) & (df['floor'] < df['floor_max'])).astype(int)
        df['is_mid_floor'] = ((df['floor'] > df['floor_max']/3) & 
                              (df['floor'] < 2*df['floor_max']/3)).astype(int)
        
        # Floor quality score
        df['floor_quality'] = np.where(df['is_top_floor'], 
                                        df['floor_ratio'] * 0.7, 
                                        df['floor_ratio'])
        
        # === AMENITIES FEATURES ===
        df['has_gas'] = (df['gas'] == 'yes').astype(int)
        df['has_hot_water'] = (df['hot_water'] == 'yes').astype(int)
        df['has_heating'] = (df['central_heating'] == 'yes').astype(int)
        
        df['total_amenities'] = df['has_gas'] + df['has_hot_water'] + df['has_heating']
        df['full_amenities'] = (df['total_amenities'] == 3).astype(int)
        df['no_amenities'] = (df['total_amenities'] == 0).astype(int)
        
        # === CEILING HEIGHT FEATURES ===
        df['ceil_height'] = df['ceil_height'].clip(2.0, 5.0)
        df['high_ceiling'] = (df['ceil_height'] >= 3.0).astype(int)
        df['very_high_ceiling'] = (df['ceil_height'] >= 3.5).astype(int)
        df['ceiling_volume'] = df['total_area'] * df['ceil_height']
        
        # === ROOM CONFIGURATION ===
        df['is_studio'] = (df['rooms_count'] == 0).astype(int)
        df['is_one_room'] = (df['rooms_count'] == 1).astype(int)
        df['is_two_room'] = (df['rooms_count'] == 2).astype(int)
        df['is_three_room'] = (df['rooms_count'] == 3).astype(int)
        df['is_three_plus'] = (df['rooms_count'] >= 3).astype(int)
        
        # === BUILDING TYPE ===
        df['is_high_rise'] = (df['floor_max'] >= 15).astype(int)
        df['is_low_rise'] = (df['floor_max'] <= 5).astype(int)
        df['is_mid_rise'] = ((df['floor_max'] > 5) & (df['floor_max'] < 15)).astype(int)
        df['is_stalin'] = ((df['building_age'] >= 60) & (df['building_age'] <= 80) & 
                           (df['ceil_height'] >= 3.0)).astype(int)
        df['is_khrushchev'] = ((df['building_age'] >= 50) & (df['building_age'] <= 70) & 
                               (df['ceil_height'] < 2.7)).astype(int)
        
        # === QUALITY SCORE ===
        df['quality_score'] = (
            df['full_amenities'] * 3 +
            df['high_ceiling'] * 2 +
            df['is_good_floor'] * 2 +
            (1 - df['is_ground_floor']) * 1 +
            (1 - df['is_top_floor']) * 1 +
            df['is_new_build'] * 2 +
            df['is_mid_floor'] * 1
        )
        
        # === INTERACTION FEATURES ===
        df['area_x_age'] = df['total_area'] * np.log1p(df['building_age'])
        df['area_x_floor'] = df['total_area'] * df['floor_quality']
        df['rooms_x_area'] = df['rooms_count'] * df['total_area']
        df['quality_x_area'] = df['quality_score'] * df['total_area']
        df['amenities_x_area'] = df['total_amenities'] * df['total_area']
        df['ceiling_x_area'] = df['ceil_height'] * df['total_area']
        df['age_x_amenities'] = df['building_age'] * df['total_amenities']
        
        # === POLYNOMIAL FEATURES ===
        df['total_area_squared'] = df['total_area'] ** 2
        df['rooms_count_squared'] = df['rooms_count'] ** 2
        
        # === TARGET ENCODING ===
        df['district_price'] = df['district_name'].map(
            self.encodings['district_encoding']
        ).fillna(0)
        
        if 'extra_area_type_name' in df.columns and self.encodings.get('extra_encoding'):
            df['extra_type_price'] = df['extra_area_type_name'].map(
                self.encodings['extra_encoding']
            ).fillna(0)
        else:
            df['extra_type_price'] = 0
        
        # Drop categorical columns
        df = df.drop(['gas', 'hot_water', 'central_heating', 'district_name'], 
                     axis=1, errors='ignore')
        if 'extra_area_type_name' in df.columns:
            df = df.drop(['extra_area_type_name'], axis=1)
        
        # Ensure all required features are present
        for feature in self.feature_names:
            if feature not in df.columns:
                df[feature] = 0
        
        # Select only required features in correct order
        df = df[self.feature_names]
        
        return df
    
    def predict(self, input_data):
        """
        Make price prediction for given input
        
        Args:
            input_data (dict or DataFrame): Input features
            
        Returns:
            dict: Prediction results with prices in RUB, LKR, and USD
        """
        # Map Sri Lankan district to Russian district if needed
        if 'sri_lankan_district' in input_data:
            input_data['district_name'] = self.map_sri_lankan_district(
                input_data['sri_lankan_district']
            )
        
        # Create features
        features_df = self.create_features(input_data)
        
        # Scale features
        features_scaled = self.scaler.transform(features_df)
        
        # Get predictions from all models
        predictions_log = []
        weights = []
        
        for name in ['XGBoost', 'LightGBM', 'CatBoost']:
            if name in self.models:
                pred_log = self.models[name].predict(features_scaled)
                predictions_log.append(pred_log[0])
                weights.append(self.model_info['weights'].get(name, 1/3))
        
        # Weighted ensemble prediction
        weights = np.array(weights) / sum(weights)
        ensemble_pred_log = np.average(predictions_log, weights=weights)
        ensemble_pred_rub = np.expm1(ensemble_pred_log)
        
        # Convert to LKR and USD
        ensemble_pred_lkr = self.convert_currency(ensemble_pred_rub, 'LKR')
        ensemble_pred_usd = self.convert_currency(ensemble_pred_rub, 'USD')
        
        # Calculate prediction interval (approximate)
        pred_std = np.std(predictions_log)
        lower_bound_rub = np.expm1(ensemble_pred_log - 1.96 * pred_std)
        upper_bound_rub = np.expm1(ensemble_pred_log + 1.96 * pred_std)
        
        lower_bound_lkr = self.convert_currency(lower_bound_rub, 'LKR')
        upper_bound_lkr = self.convert_currency(upper_bound_rub, 'LKR')
        lower_bound_usd = self.convert_currency(lower_bound_rub, 'USD')
        upper_bound_usd = self.convert_currency(upper_bound_rub, 'USD')
        
        return {
            'predicted_price': {
                'rub': float(ensemble_pred_rub),
                'lkr': float(ensemble_pred_lkr),
                'usd': float(ensemble_pred_usd),
                'rub_formatted': f"₽{ensemble_pred_rub:,.0f}",
                'lkr_formatted': f"Rs. {ensemble_pred_lkr:,.2f}",
                'usd_formatted': f"${ensemble_pred_usd:,.2f}"
            },
            'confidence_interval': {
                'rub': {
                    'lower': float(lower_bound_rub),
                    'upper': float(upper_bound_rub),
                    'lower_formatted': f"₽{lower_bound_rub:,.0f}",
                    'upper_formatted': f"₽{upper_bound_rub:,.0f}"
                },
                'lkr': {
                    'lower': float(lower_bound_lkr),
                    'upper': float(upper_bound_lkr),
                    'lower_formatted': f"Rs. {lower_bound_lkr:,.2f}",
                    'upper_formatted': f"Rs. {upper_bound_lkr:,.2f}"
                },
                'usd': {
                    'lower': float(lower_bound_usd),
                    'upper': float(upper_bound_usd),
                    'lower_formatted': f"${lower_bound_usd:,.2f}",
                    'upper_formatted': f"${upper_bound_usd:,.2f}"
                }
            },
            'individual_predictions': {
                'XGBoost': {
                    'rub': float(np.expm1(predictions_log[0])),
                    'lkr': float(self.convert_currency(np.expm1(predictions_log[0]), 'LKR')),
                    'usd': float(self.convert_currency(np.expm1(predictions_log[0]), 'USD'))
                },
                'LightGBM': {
                    'rub': float(np.expm1(predictions_log[1])),
                    'lkr': float(self.convert_currency(np.expm1(predictions_log[1]), 'LKR')),
                    'usd': float(self.convert_currency(np.expm1(predictions_log[1]), 'USD'))
                },
                'CatBoost': {
                    'rub': float(np.expm1(predictions_log[2])),
                    'lkr': float(self.convert_currency(np.expm1(predictions_log[2]), 'LKR')),
                    'usd': float(self.convert_currency(np.expm1(predictions_log[2]), 'USD'))
                }
            },
            'exchange_rates': self.EXCHANGE_RATES,
            'district_mapping': input_data.get('sri_lankan_district', 'N/A') + ' → ' + input_data.get('district_name', 'N/A'),
            'model_info': {
                'ensemble_weights': {
                    name: float(weight) 
                    for name, weight in zip(['XGBoost', 'LightGBM', 'CatBoost'], weights)
                },
                'r2_score': self.model_info.get('ensemble_performance', {}).get('r2_original', 0),
                'mape': self.model_info.get('ensemble_performance', {}).get('mape', 0)
            }
        }
    
    def get_model_performance(self):
        """
        Get model performance metrics
        
        Returns:
            dict: Performance metrics
        """
        return self.model_info.get('ensemble_performance', {})
    
    @staticmethod
    def get_sri_lankan_districts():
        """
        Get list of supported Sri Lankan districts
        
        Returns:
            list: List of district names
        """
        return list(FlatPricePredictor.DISTRICT_MAPPING.keys())


if __name__ == "__main__":
    # Test the model
    predictor = FlatPricePredictor()
    
    # Example prediction with Sri Lankan district
    test_input = {
        'kitchen_area': 10.0,
        'bath_area': 5.0,
        'other_area': 0.0,
        'gas': 'yes',
        'hot_water': 'yes',
        'central_heating': 'yes',
        'extra_area': 0.0,
        'extra_area_count': 0,
        'year': 2015,
        'ceil_height': 2.8,
        'floor_max': 10,
        'floor': 5,
        'total_area': 50.0,
        'bath_count': 1,
        'extra_area_type_name': '',
        'sri_lankan_district': 'Colombo',
        'rooms_count': 2
    }
    
    result = predictor.predict(test_input)
    print("\nTest Prediction:")
    print(f"Price in RUB: {result['predicted_price']['rub_formatted']}")
    print(f"Price in LKR: {result['predicted_price']['lkr_formatted']}")
    print(f"Price in USD: {result['predicted_price']['usd_formatted']}")
    print(f"\nDistrict Mapping: {result['district_mapping']}")
