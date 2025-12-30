import pandas as pd
import numpy as np

def calculate_kpis(df):
    """
    Temel KPI'ları hesaplar: Toplam Satış, Toplam Adet, Benzersiz Ürün Sayısı
    """
    total_sales = df['toplam_tutar'].sum() if 'toplam_tutar' in df.columns else 0
    total_quantity = df['adet'].sum() if 'adet' in df.columns else 0
    unique_products = df['urun_kodu'].nunique() if 'urun_kodu' in df.columns else 0
    
    return {
        "total_sales": total_sales,
        "total_quantity": total_quantity,
        "unique_products": unique_products
    }

def analyze_trends(df, period='M'):
    """
    Ürün bazlı satış trendlerini analiz eder.
    
    Args:
        df (pd.DataFrame): Satış verisi
        period (str): Gruplama periyodu ('M' = Aylık, 'W' = Haftalık)
    
    Returns:
        pd.DataFrame: Ürün bazlı trend analiz tablosu
    """
    if df.empty:
        return pd.DataFrame()

    # Tarihe göre sırala
    df = df.sort_values('tarih')
    
    # Dönem sütunu ekle (Yıl-Ay)
    df['period'] = df['tarih'].dt.to_period(period)
    
    # Ürün ve Dönem bazında satışları topla
    monthly_sales = df.groupby(['urun_kodu', 'urun_adi', 'period'])['toplam_tutar'].sum().reset_index()
    
    # Pivot tablo oluştur: Satırlar=Ürünler, Sütunlar=Dönemler, Değerler=Satış
    pivot_df = monthly_sales.pivot(index=['urun_kodu', 'urun_adi'], columns='period', values='toplam_tutar').fillna(0)
    
    results = []
    
    for product, row in pivot_df.iterrows():
        sales_values = row.values
        
        # Basit Trend Hesabı: Son dönem vs Önceki dönem
        if len(sales_values) >= 2:
            last_value = sales_values[-1]
            prev_value = sales_values[-2]
            
            # Yüzre değişim
            if prev_value > 0:
                change_pct = ((last_value - prev_value) / prev_value) * 100
            else:
                change_pct = 100 if last_value > 0 else 0
                
            # Trend durumu
            if change_pct > 10:
                trend_status = "Yükselişte ↗"
            elif change_pct < -10:
                trend_status = "Düşüşte ↘"
            else:
                trend_status = "Stabil →"
        else:
            change_pct = 0
            trend_status = "Yeni / Yetersiz Veri"
            
        results.append({
            "urun_kodu": product[0],
            "urun_adi": product[1],
            "son_satis": sales_values[-1],
            "degisim_yuzde": change_pct,
            "trend": trend_status
        })
        
    return pd.DataFrame(results)

def get_sales_over_time(df, period='M'):
    """
    Zaman içindeki toplam satış grafiğini hazırlar.
    """
    if df.empty:
        return pd.DataFrame()
        
    df = df.copy()
    df['period_dt'] = df['tarih'].dt.to_period(period).dt.to_timestamp()
    
    sales_over_time = df.groupby('period_dt')['toplam_tutar'].sum().reset_index()
    sales_over_time.columns = ['tarih', 'toplam_satis']
    return sales_over_time

def get_category_performance(df):
    """
    Kategori bazlı performans analizi yapar.
    """
    if df.empty:
        return pd.DataFrame()
        
    cat_perf = df.groupby('kategori').agg({
        'toplam_tutar': 'sum',
        'adet': 'sum',
        'urun_kodu': 'nunique'
    }).reset_index()
    
    cat_perf.columns = ['kategori', 'ciro', 'satis_adeti', 'urun_cesidi']
    return cat_perf.sort_values('ciro', ascending=False)
