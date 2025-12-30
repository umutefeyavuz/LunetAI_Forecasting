import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def forecast_next_period(df, period='M', horizon=3):
    """
    Toplam satışlar için basit lineer regresyon tahmini yapar.
    
    Args:
        df: Satış verisi
        period: Gruplama periyodu
        horizon: Kaç dönem ileri tahmin edileceği
        
    Returns:
        pd.DataFrame: Tarih ve Tahmini Satış içeren tablo
    """
    if df.empty:
        return pd.DataFrame()
        
    # Veriyi dönemsel grupla
    df = df.copy()
    df['period_dt'] = df['tarih'].dt.to_period(period).dt.to_timestamp()
    monthly = df.groupby('period_dt')['toplam_tutar'].sum().reset_index()
    
    if len(monthly) < 2:
        return pd.DataFrame() # Tahmin için en az 2 nokta lazım
        
    # Regresyon hazırlığı
    monthly['ordinal'] = monthly['period_dt'].map(pd.Timestamp.toordinal)
    
    X = monthly[['ordinal']]
    y = monthly['toplam_tutar']
    
    model = LinearRegression()
    model.fit(X, y)
    
    # Gelecek tarihleri oluştur
    last_date = monthly['period_dt'].max()
    future_dates = pd.date_range(start=last_date, periods=horizon+1, freq=period)[1:]
    
    future_ordinal = pd.DataFrame({'ordinal': future_dates.map(pd.Timestamp.toordinal)})
    predictions = model.predict(future_ordinal)
    
    forecast_df = pd.DataFrame({
        'tarih': future_dates,
        'tahmin': predictions
    })
    
    # Negatif tahminleri sıfırla (Satış negatif olamaz)
    forecast_df['tahmin'] = forecast_df['tahmin'].clip(lower=0)
    
    return forecast_df
