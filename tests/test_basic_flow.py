import sys
import os
import pandas as pd

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data_loader import load_data
from core.analyzer import calculate_kpis, analyze_trends
from app.config import DATA_DIR

def test_flow():
    print("Test: Analyzing sample data...")
    
    sample_file = os.path.join(DATA_DIR, "sample", "sample_sales.csv")
    
    # 1. Load Data
    try:
        df = load_data(sample_file)
        print(f"✅ Data Loaded. Shape: {df.shape}")
    except Exception as e:
        print(f"❌ Data Load Failed: {e}")
        return

    # 2. Check KPIs
    kpis = calculate_kpis(df)
    print(f"✅ KPIs Calculated: {kpis}")
    
    # 3. Analyze Trends
    trends = analyze_trends(df, period='M')
    print("✅ Trends Analyzed:")
    print(trends[['urun_adi', 'trend', 'degisim_yuzde']].to_string())

    print("\nSUCCESS: All core modules seems to be working.")

if __name__ == "__main__":
    test_flow()
