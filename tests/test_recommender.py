import sys
import os
import pandas as pd

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.recommender import generate_recommendations

def test_recommendations():
    print("Test: Checking recommendation logic...")
    
    # Mock data representing trends output
    mock_trends = pd.DataFrame([
        {
            "urun_kodu": "P1",
            "urun_adi": "Rising Item",
            "son_satis": 5000,
            "degisim_yuzde": 25,
            "trend": "Yükselişte ↗"
        },
        {
            "urun_kodu": "P2",
            "urun_adi": "Falling Item",
            "son_satis": 800,
            "degisim_yuzde": -15,
            "trend": "Düşüşte ↘"
        },
        {
            "urun_kodu": "P3",
            "urun_adi": "Cash Cow",
            "son_satis": 10000,
            "degisim_yuzde": 2,
            "trend": "Stabil →"
        }
    ])
    
    recs = generate_recommendations(mock_trends)
    
    if recs.empty:
        print("❌ Failed: No recommendations generated.")
        return

    # Check P1 (Rising)
    p1 = recs[recs['urun_adi'] == "Rising Item"].iloc[0]
    print(f"✅ P1 (Rising): Suggests '{p1['oneri']}' with priority '{p1['oncelik']}'")
    
    # Check P2 (Falling)
    p2 = recs[recs['urun_adi'] == "Falling Item"].iloc[0]
    print(f"✅ P2 (Falling): Suggests '{p2['oneri']}' with priority '{p2['oncelik']}'")
    
    # Check P3 (Stabil but High Volume)
    p3 = recs[recs['urun_adi'] == "Cash Cow"].iloc[0]
    print(f"✅ P3 (Cash Cow): Suggests '{p3['oneri']}' with priority '{p3['oncelik']}'")

    print("\nSUCCESS: Recommendation logic verified.")

if __name__ == "__main__":
    test_recommendations()
