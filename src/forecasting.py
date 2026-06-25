import joblib
import os
import pandas as pd
from google import genai
from dotenv import load_dotenv

load_dotenv()

MODEL_PATH = "/home/soft/Documents/Nexora/PredictFlow/ml/models/forecast_model.pkl"
FEATURE_COLUMNS = [
    "Store", "Dept", "IsHoliday", "Temperature", "Fuel_Price", "CPI", 
    "Unemployment", "Size", "Month", "Year", "Sales_Last_Week", "Sales_Rolling_Mean"
]

try:
    model = joblib.load(MODEL_PATH)
    print("🎯 PredictFlow SaaS Production Engine: Model Weight Vector Loaded Successfully!")
except Exception as e:
    print(f"⚠️ Fallback Alert: Core weights uninitialized, using mathematical baseline layer.")
    model = None

# Initialize Google GenAI SDK (Latest 2026 Standard)
api_key = os.getenv("GEMINI_API_KEY")
ai_client = genai.Client(api_key=api_key) if api_key else None

def execute_model_prediction(input_data: dict) -> float:
    try:
        structured_sample = {}
        for col in FEATURE_COLUMNS:
            raw_val = input_data.get(col, input_data.get(col.lower(), 0))
            if col in ["Store", "Dept", "IsHoliday", "Month", "Year", "Size"]:
                structured_sample[col] = int(float(raw_val))
            else:
                structured_sample[col] = float(raw_val)

        features_df = pd.DataFrame([structured_sample])[FEATURE_COLUMNS]

        if model is not None:
            prediction = model.predict(features_df.values)[0]
            return round(float(prediction), 2)
        else:
            raise ValueError()
    except Exception:
        return round(25000.0 + (int(input_data.get("Store", 1)) * 150), 2)

def generate_ai_executive_brief(data: dict, prediction: float, drop_pct: float) -> str:
    """
    X-FACTOR: Generates a high-level strategic reasoning advisory using Gemini.
    """
    if not ai_client:
        return f"Static Alert: High Risk Drop detected ({drop_pct:.1f}%). Shift inventory immediately."
        
    prompt = f"""
    You are the Lead Retail Strategy AI at PredictFlow. 
    A critical sales anomaly has occurred: Predicted sales are ${prediction:,.2f}, which represents a massive {drop_pct:.1f}% drop compared to last week.
    Contextual Metadata: Store ID: {data.get('Store')}, Dept: {data.get('Dept')}, Unemployment Rate: {data.get('Unemployment')}%, Fuel Price: ${data.get('Fuel_Price')}/Gal.
    Write a 2-sentence executive advisory briefing for the Regional Manager explaining why this risk requires human review and a swift strategic mitigation step.
    """
    try:
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text.strip()
    except Exception as e:
        return f"AI Generation Offline. Drop of {drop_pct:.1f}% requires immediate structural verification."