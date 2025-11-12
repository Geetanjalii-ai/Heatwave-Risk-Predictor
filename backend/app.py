# """
# Flask Backend API for Heatwave Health Risk Prediction
# Integrates the trained ML model with weather API
# """

# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import pickle
# import numpy as np
# import pandas as pd
# import requests
# from datetime import datetime
# from dotenv import load_dotenv
# import os


# app = Flask(__name__)
# CORS(app)  # Enable CORS for React frontend

# # Load environment variables
# load_dotenv(override=True)

# # ✅ Correct OpenWeatherMap API Configuration
# WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
# WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"

# print("Loaded WEATHER_API_KEY:", WEATHER_API_KEY)
# if not WEATHER_API_KEY:
#     print("⚠️ WARNING: No API key found! Please check your .env file.")

# # Load trained model and preprocessing objects
# print("Loading model and preprocessing objects...")
# try:
#     with open('heat_risk_model.pkl', 'rb') as f:
#         model = pickle.load(f)
#     with open('scaler.pkl', 'rb') as f:
#         scaler = pickle.load(f)
#     with open('feature_columns.pkl', 'rb') as f:
#         feature_columns = pickle.load(f)
#     print("✓ Model loaded successfully")
# except FileNotFoundError as e:
#     print(f"Error: {e}")
#     print("Please run model_training.ipynb first to generate the model files")


# # Risk level mapping
# RISK_LEVELS = {
#     0: 'Low Risk',
#     1: 'Medium Risk',
#     2: 'High Risk'
# }

# # Advice based on risk level
# ADVICE = {
#     0: [  # Low Risk
#         "Stay hydrated by drinking water regularly",
#         "Wear appropriate clothing for the weather",
#         "Monitor weather updates throughout the day",
#         "Keep emergency contacts handy",
#         "Avoid prolonged exposure during peak hours"
#     ],
#     1: [  # Medium Risk
#         "Limit outdoor activities during peak heat hours (10 AM - 4 PM)",
#         "Drink water every 30 minutes, even if not thirsty",
#         "Take frequent breaks in shaded or air-conditioned areas",
#         "Wear sunscreen, hat, and light-colored clothing",
#         "Monitor yourself for signs of heat exhaustion",
#         "Check on elderly family members or neighbors"
#     ],
#     2: [  # High Risk
#         "Stay indoors in air-conditioned spaces as much as possible",
#         "Drink water every 15-20 minutes throughout the day",
#         "Avoid ALL strenuous activities outdoors",
#         "Wear light, loose-fitting, light-colored clothing",
#         "Never leave anyone in parked vehicles",
#         "Seek immediate medical attention if you feel dizzy or nauseous",
#         "Keep medications in cool places",
#         "Check on vulnerable individuals frequently"
#     ]
# }


# # def get_weather_data(city):
# #     """Fetch real-time weather data from OpenWeatherMap API"""
# #     try:
# #         params = {
# #             'q': city,
# #             'appid': WEATHER_API_KEY,
# #             'units': 'metric'  # Celsius
# #         }
# #         response = requests.get(WEATHER_API_URL, params=params, timeout=5)
        
# #         if response.status_code == 200:
# #             data = response.json()
# #             return {
# #                 'temperature': data['main']['temp'],
# #                 'humidity': data['main']['humidity'],
# #                 'wind_speed': data['wind']['speed'] * 3.6,  # Convert m/s to km/h
# #                 'feels_like': data['main']['feels_like'],
# #                 'description': data['weather'][0]['description'],
# #                 'success': True
# #             }
# #         else:
# #             return {'success': False, 'error': f"API Error: {response.status_code}"}
# #     except requests.exceptions.RequestException as e:
# #         return {'success': False, 'error': str(e)}

# def get_weather_data(city):
#     """Fetch real-time weather data from OpenWeatherMap API"""
#     try:
#         params = {
#             'q': city,
#             'appid': WEATHER_API_KEY,
#             'units': 'metric'
#         }
#         response = requests.get(WEATHER_API_URL, params=params, timeout=5)
#         print(f"API Call URL: {response.url}")  # ✅ for debugging

#         if response.status_code == 200:
#             data = response.json()
#             return {
#                 'temperature': data['main']['temp'],
#                 'humidity': data['main']['humidity'],
#                 'wind_speed': data['wind']['speed'] * 3.6,  # m/s → km/h
#                 'feels_like': data['main']['feels_like'],
#                 'description': data['weather'][0]['description'],
#                 'success': True
#             }
#         else:
#             print("❌ API Error:", response.text)
#             return {'success': False, 'error': f"API Error: {response.status_code} - {response.text}"}

#     except requests.exceptions.RequestException as e:
#         print("❌ Request Exception:", e)
#         return {'success': False, 'error': str(e)}



# def preprocess_input(data):
#     """Preprocess user input to match model training format"""
    
#     # Extract features
#     features = {
#         'temperature': data['temperature'],
#         'humidity': data['humidity'],
#         'wind_speed': data['wind_speed'],
#         'age': data['age']
#     }
    
#     # Create DataFrame
#     df = pd.DataFrame([features])
    
#     # One-hot encode health condition
#     health_condition = data.get('health_condition', 'healthy')
#     health_categories = ['healthy', 'heart_disease', 'diabetes', 'respiratory', 'kidney', 'multiple']
#     for cat in health_categories:
#         df[f'health_{cat}'] = 1 if health_condition == cat else 0
    
#     # One-hot encode occupation
#     occupation = data.get('occupation', 'indoor')
#     occupation_categories = ['indoor', 'outdoor', 'construction', 'delivery', 'agriculture', 'retired']
#     for cat in occupation_categories:
#         df[f'occupation_{cat}'] = 1 if occupation == cat else 0
    
#     # Ensure all feature columns exist (in case of missing categories)
#     for col in feature_columns:
#         if col not in df.columns:
#             df[col] = 0
    
#     # Reorder columns to match training
#     df = df[feature_columns]
    
#     # Scale numerical features
#     numerical_cols = ['temperature', 'humidity', 'wind_speed', 'age']
#     df[numerical_cols] = scaler.transform(df[numerical_cols])
    
#     return df


# @app.route('/predict', methods=['POST'])
# def predict():
#     """Main prediction endpoint"""
#     try:
#         data = request.json
        
#         # Validate required fields
#         required_fields = ['name', 'age', 'city']
#         for field in required_fields:
#             if field not in data:
#                 return jsonify({'error': f'Missing required field: {field}'}), 400
        
#         # Get weather data
#         print(f"Fetching weather for {data['city']}...")
#         weather = get_weather_data(data['city'])
        
#         if not weather['success']:
#             # Fallback to default values if weather API fails
#             print(f"Weather API failed: {weather.get('error')}")
#             weather = {
#                 'temperature': 32,
#                 'humidity': 60,
#                 'wind_speed': 10,
#                 'feels_like': 34,
#                 'description': 'Weather data unavailable',
#                 'success': False
#             }
        
#         # Prepare input for model
#         model_input = {
#             'temperature': weather['temperature'],
#             'humidity': weather['humidity'],
#             'wind_speed': weather['wind_speed'],
#             'age': int(data['age']),
#             'health_condition': data.get('health_condition', 'none'),
#             'occupation': data.get('occupation', 'indoor')
#         }
        
#         # Map 'none' to 'healthy' for model
#         if model_input['health_condition'] == 'none':
#             model_input['health_condition'] = 'healthy'
        
#         # Preprocess input
#         processed_input = preprocess_input(model_input)
        
#         # Make prediction
#         prediction = model.predict(processed_input)[0]
#         probabilities = model.predict_proba(processed_input)[0]
        
#         # Calculate overall risk score (0-1)
#         risk_score = probabilities[prediction]
        
#         # Prepare response
#         response = {
#             'name': data['name'],
#             'risk_level': RISK_LEVELS[prediction],
#             'risk_level_code': int(prediction),
#             'risk_score': float(risk_score),
#             'probabilities': {
#                 'low': float(probabilities[0]),
#                 'medium': float(probabilities[1]),
#                 'high': float(probabilities[2])
#             },
#             'temperature': float(weather['temperature']),
#             'humidity': int(weather['humidity']),
#             'wind_speed': float(weather['wind_speed']),
#             'feels_like': float(weather['feels_like']),
#             'weather_description': weather['description'],
#             'advice': ADVICE[prediction],
#             'timestamp': datetime.now().isoformat()
#         }
        
#         print(f"✓ Prediction: {RISK_LEVELS[prediction]} for {data['name']}")
#         return jsonify(response), 200
        
#     except Exception as e:
#         print(f"Error in prediction: {str(e)}")
#         return jsonify({'error': f'Prediction failed: {str(e)}'}), 500


# @app.route('/health', methods=['GET'])
# def health_check():
#     """Health check endpoint"""
#     return jsonify({
#         'status': 'healthy',
#         'model_loaded': 'model' in globals(),
#         'timestamp': datetime.now().isoformat()
#     }), 200


# @app.route('/weather/<city>', methods=['GET'])
# def get_weather(city):
#     """Get weather data for a specific city"""
#     weather = get_weather_data(city)
#     if weather['success']:
#         return jsonify(weather), 200
#     else:
#         return jsonify({'error': weather['error']}), 400


# @app.route('/risk-factors', methods=['GET'])
# def get_risk_factors():
#     """Get information about risk factors"""
#     return jsonify({
#         'risk_levels': RISK_LEVELS,
#         'health_conditions': [
#             'healthy',
#             'heart_disease',
#             'diabetes',
#             'respiratory',
#             'kidney',
#             'multiple'
#         ],
#         'occupations': [
#             'indoor',
#             'outdoor',
#             'construction',
#             'delivery',
#             'agriculture',
#             'retired'
#         ],
#         'advice_by_level': ADVICE
#     }), 200


# if __name__ == '__main__':
#     print("\n" + "=" * 70)
#     print("HEATWAVE HEALTH RISK PREDICTION API")
#     print("=" * 70)
#     print("\nEndpoints:")
#     print("  POST /predict          - Get risk prediction")
#     print("  GET  /health           - Health check")
#     print("  GET  /weather/<city>   - Get weather data")
#     print("  GET  /risk-factors     - Get risk factor information")
#     print("\n" + "=" * 70)
#     print("\nStarting server on http://localhost:5000")
#     print("Press Ctrl+C to stop")
#     print("=" * 70 + "\n")
    
#     app.run(debug=True, host='0.0.0.0', port=5000) 

"""
Flask Backend API for Heatwave Health Risk Prediction
Integrates ML model, Weather API (.env-based)
WITH COMPREHENSIVE DEBUG LOGGING
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
import os
from datetime import datetime
import requests
from dotenv import load_dotenv

# -------------------------------------------------------------------------
# Initialize Flask and Load Environment Variables
# -------------------------------------------------------------------------
app = Flask(__name__)
CORS(app)

load_dotenv(override=True)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

print("Loading model and preprocessing objects...")
try:
    with open('model/heat_risk_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('model/scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('model/feature_columns.pkl', 'rb') as f:
        feature_columns = pickle.load(f)

    print("✅ Model loaded successfully")
    print(f"✅ Feature columns ({len(feature_columns)}): {feature_columns[:10]}...")
    MODEL_LOADED = True

except FileNotFoundError as e:
    print(f"⚠️ Model files not found: {e}")
    MODEL_LOADED = False


# -------------------------------------------------------------------------
# Risk Levels & Advice
# -------------------------------------------------------------------------
RISK_LEVELS = {
    0: "Low Risk",
    1: "Medium Risk",
    2: "High Risk"
}

ADVICE = {
    0: [
        "Stay hydrated by drinking water regularly",
        "Wear appropriate clothing for the weather",
        "Monitor weather updates throughout the day",
        "Keep emergency contacts handy",
    ],
    1: [
        "Limit outdoor activities during peak heat hours (10 AM - 4 PM)",
        "Drink water every 30 minutes, even if not thirsty",
        "Take frequent breaks in shaded or air-conditioned areas",
        "Wear sunscreen, hat, and light-colored clothing",
        "Monitor yourself for signs of heat exhaustion",
    ],
    2: [
        "Stay indoors in air-conditioned spaces as much as possible",
        "Drink water every 15-20 minutes throughout the day",
        "Avoid ALL strenuous activities outdoors",
        "Wear light, loose-fitting clothing",
        "Seek immediate medical attention if you feel dizzy or nauseous",
        "Check on vulnerable individuals frequently",
    ],
}

# -------------------------------------------------------------------------
# Weather API Function
# -------------------------------------------------------------------------
def get_weather_data(city):
    """Fetch real-time weather data from OpenWeatherMap API"""
    try:
        WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": "metric"
        }

        print(f"📡 Fetching weather for: {city}")
        response = requests.get(WEATHER_API_URL, params=params, timeout=5)

        if response.status_code == 200:
            data = response.json()
            weather_data = {
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"] * 3.6,
                "feels_like": data["main"]["feels_like"],
                "description": data["weather"][0]["description"],
                "success": True,
            }
            print(f"✅ Weather: {weather_data['temperature']}°C, {weather_data['humidity']}% humidity")
            return weather_data
        else:
            print(f"⚠️ Weather API error: {response.status_code}")
            return {"success": False, "error": f"API Error: {response.status_code}"}
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Weather API exception: {e}")
        return {"success": False, "error": str(e)}

# -------------------------------------------------------------------------
# Data Preprocessing
# -------------------------------------------------------------------------
def preprocess_input(data):
    """Preprocess user input to match model training format"""
    if not MODEL_LOADED:
        raise Exception("Model not loaded")

    print(f"\n🔧 Preprocessing input...")
    print(f"   Raw input: temp={data['temperature']}, humidity={data['humidity']}, age={data['age']}")

    features = {
        "temperature": data["temperature"],
        "humidity": data["humidity"],
        "wind_speed": data.get("wind_speed", 10),
        "age": data["age"],
    }

    df = pd.DataFrame([features])

    health_condition = data.get("health_condition", "healthy")
    if health_condition == "none":
        health_condition = "healthy"

    print(f"   Health: {health_condition}, Occupation: {data.get('occupation', 'indoor')}")

    health_categories = ["healthy", "heart_disease", "diabetes", "respiratory", "kidney", "multiple"]
    for cat in health_categories:
        df[f"health_{cat}"] = 1 if health_condition == cat else 0

    occupation = data.get("occupation", "indoor")
    occupation_categories = ["indoor", "outdoor", "construction", "delivery", "agriculture", "retired"]
    for cat in occupation_categories:
        df[f"occupation_{cat}"] = 1 if occupation == cat else 0

    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_columns]

    # Store original values before scaling
    original_values = df[["temperature", "humidity", "wind_speed", "age"]].copy()
    
    numerical_cols = ["temperature", "humidity", "wind_speed", "age"]
    df[numerical_cols] = scaler.transform(df[numerical_cols])

    print(f"   Original values: {original_values.iloc[0].to_dict()}")
    print(f"   After scaling: temp={df['temperature'].iloc[0]:.3f}, humidity={df['humidity'].iloc[0]:.3f}, age={df['age'].iloc[0]:.3f}")
    print(f"   Total features: {len(df.columns)}")

    return df

# -------------------------------------------------------------------------
# Prediction Route (WITH EXTENSIVE DEBUG LOGGING)
# -------------------------------------------------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    """Main prediction endpoint"""
    
    print("\n" + "=" * 80)
    print("🔥 NEW PREDICTION REQUEST")
    print("=" * 80)
    
    if not MODEL_LOADED:
        print("❌ ERROR: Model not loaded!")
        return jsonify({"error": "Model not loaded. Please train the model first."}), 500

    try:
        data = request.json
        print(f"📥 Received data: {data}")
        
        required = ["name", "age", "city"]
        for field in required:
            if field not in data:
                print(f"❌ Missing field: {field}")
                return jsonify({"error": f"Missing field: {field}"}), 400

        print(f"\n👤 User: {data['name']}, Age: {data['age']}, City: {data['city']}")
        print(f"   Health: {data.get('health_condition', 'none')}, Occupation: {data.get('occupation', 'indoor')}")

        # Get weather
        weather = get_weather_data(data["city"])
        if not weather["success"]:
            print("⚠️ Using default weather values")
            weather = {
                "temperature": 28, 
                "humidity": 60, 
                "wind_speed": 10, 
                "feels_like": 30, 
                "description": "Unavailable"
            }

        # Prepare model input
        model_input = {
            "temperature": weather["temperature"],
            "humidity": weather["humidity"],
            "wind_speed": weather["wind_speed"],
            "age": int(data["age"]),
            "health_condition": data.get("health_condition", "none"),
            "occupation": data.get("occupation", "indoor"),
        }

        print(f"\n🎯 Model input prepared:")
        print(f"   Temperature: {model_input['temperature']}°C")
        print(f"   Humidity: {model_input['humidity']}%")
        print(f"   Wind Speed: {model_input['wind_speed']} km/h")
        print(f"   Age: {model_input['age']}")
        print(f"   Health: {model_input['health_condition']}")
        print(f"   Occupation: {model_input['occupation']}")

        # Preprocess
        processed = preprocess_input(model_input)
        
        # Predict
        print(f"\n🤖 Making prediction...")
        prediction = model.predict(processed)[0]
        probabilities = model.predict_proba(processed)[0]
        risk_score = float(probabilities[prediction])

        print(f"\n📊 PREDICTION RESULTS:")
        print(f"   Predicted Class: {prediction}")
        print(f"   Risk Level: {RISK_LEVELS[prediction]}")
        print(f"   Probabilities:")
        print(f"      Low Risk:    {probabilities[0]:.4f} ({probabilities[0]*100:.2f}%)")
        print(f"      Medium Risk: {probabilities[1]:.4f} ({probabilities[1]*100:.2f}%)")
        print(f"      High Risk:   {probabilities[2]:.4f} ({probabilities[2]*100:.2f}%)")
        print(f"   Confidence in {RISK_LEVELS[prediction]}: {risk_score:.4f} ({risk_score*100:.2f}%)")

        # Sanity check
        if prediction == 2 and model_input['temperature'] < 25 and model_input['health_condition'] == 'healthy':
            print("\n⚠️⚠️⚠️ WARNING: Suspicious prediction!")
            print(f"   High risk for low temp ({model_input['temperature']}°C) and healthy person!")
            print(f"   This suggests model needs retraining!")

        response = {
            "name": data["name"],
            "risk_level": RISK_LEVELS[prediction],
            "risk_level_code": int(prediction),
            "risk_score": risk_score,
            "probabilities": {
                "low": float(probabilities[0]),
                "medium": float(probabilities[1]),
                "high": float(probabilities[2]),
            },
            "temperature": float(weather["temperature"]),
            "humidity": int(weather["humidity"]),
            "wind_speed": float(weather["wind_speed"]),
            "feels_like": float(weather["feels_like"]),
            "weather_description": weather["description"],
            "advice": ADVICE[prediction],
            "timestamp": datetime.now().isoformat(),
            "city": data["city"],
        }

        print(f"\n✅ Response prepared and sending to frontend")
        print("=" * 80 + "\n")

        return jsonify(response), 200

    except Exception as e:
        print(f"\n❌ PREDICTION FAILED!")
        print(f"   Error: {str(e)}")
        import traceback
        traceback.print_exc()
        print("=" * 80 + "\n")
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

# -------------------------------------------------------------------------
# Additional Routes
# -------------------------------------------------------------------------
@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "model_loaded": MODEL_LOADED,
        "timestamp": datetime.now().isoformat(),
    }), 200


@app.route("/weather/<city>", methods=["GET"])
def get_weather(city):
    weather = get_weather_data(city)
    return jsonify(weather if weather["success"] else {"error": weather["error"]}), 200 if weather["success"] else 400


@app.route("/test-model", methods=["GET"])
def test_model():
    """Test endpoint to verify model sanity"""
    if not MODEL_LOADED:
        return jsonify({"error": "Model not loaded"}), 500
    
    test_cases = [
        {"temp": 20, "hum": 50, "wind": 15, "age": 18, "health": "healthy", "occ": "indoor", "expected": "Low"},
        {"temp": 35, "hum": 70, "wind": 5, "age": 50, "health": "healthy", "occ": "outdoor", "expected": "Medium"},
        {"temp": 42, "hum": 80, "wind": 3, "age": 70, "health": "heart_disease", "occ": "outdoor", "expected": "High"},
    ]
    
    results = []
    for case in test_cases:
        model_input = {
            "temperature": case["temp"],
            "humidity": case["hum"],
            "wind_speed": case["wind"],
            "age": case["age"],
            "health_condition": case["health"],
            "occupation": case["occ"]
        }
        
        processed = preprocess_input(model_input)
        pred = model.predict(processed)[0]
        proba = model.predict_proba(processed)[0]
        
        results.append({
            "input": case,
            "predicted": RISK_LEVELS[pred],
            "expected": case["expected"],
            "match": RISK_LEVELS[pred].startswith(case["expected"]),
            "probabilities": {
                "low": float(proba[0]),
                "medium": float(proba[1]),
                "high": float(proba[2])
            }
        })
    
    return jsonify({"test_results": results}), 200


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("🌡️  HEATWAVE HEALTH RISK PREDICTION API (DEBUG MODE)")
    print("=" * 80)
    print(f"  Model Loaded: {'✅' if MODEL_LOADED else '❌'}")
    print(f"  Weather API Key: {'✅ Configured' if WEATHER_API_KEY else '❌ Missing'}")
    print("\nAvailable Endpoints:")
    print("  POST /predict        - Main prediction endpoint")
    print("  GET  /weather/<city> - Get weather data")
    print("  GET  /health         - Health check")
    print("  GET  /test-model     - Test model sanity")
    print("=" * 80)
    print("\n🚀 Starting server...")
    print("=" * 80 + "\n")

    app.run(debug=True, host="0.0.0.0", port=5000)