import sys
import os
import pandas as pd

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data_loader import load_data
from app.config import DATA_DIR
from core.forecaster import forecast_next_period

def test_forecast():
    print("Test: Checking forecasting module...")
    
    sample_file = os.path.join(DATA_DIR, "sample", "sample_sales.csv")
    try:
        df = load_data(sample_file)
    except Exception as e:
        print(f"❌ Load failed: {e}")
        return

    # Forecast
    print("\n--- Sales Forecast (Next 3 Months) ---")
    fc = forecast_next_period(df, 'M', 3)
    if not fc.empty:
        print(fc.to_string())
        print("✅ Forecast generated successfully.")
    else:
        print("⚠️ Forecast returned empty (might be insufficient data in sample).")

if __name__ == "__main__":
    test_forecast()
