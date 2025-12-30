import sys
import os
import pandas as pd

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data_loader import load_data
from app.config import DATA_DIR
from core.analyzer import get_sales_over_time, get_category_performance

def test_graphs():
    print("Test: Checking graph data modules...")
    
    sample_file = os.path.join(DATA_DIR, "sample", "sample_sales.csv")
    try:
        df = load_data(sample_file)
    except Exception as e:
        print(f"❌ Load failed: {e}")
        return

    # 1. Sales Over Time
    print("\n--- Sales Over Time (Monthly) ---")
    sot = get_sales_over_time(df, 'M')
    if not sot.empty:
        print(sot.to_string())
        print("✅ Sales over time calculated.")
    else:
        print("❌ Sales over time is empty.")

    # 2. Category Performance
    print("\n--- Category Performance ---")
    cat = get_category_performance(df)
    if not cat.empty:
        print(cat.to_string())
        print("✅ Category performance calculated.")
    else:
        print("❌ Category performance is empty.")

if __name__ == "__main__":
    test_graphs()
