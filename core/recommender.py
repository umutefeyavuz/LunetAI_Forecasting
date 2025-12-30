import pandas as pd

def generate_recommendations(trends_df):
    """
    Trend verilerine dayanarak aksiyon önerileri üretir.
    
    Args:
        trends_df (pd.DataFrame): analyze_trends fonksiyonundan gelen trend verisi
        
    Returns:
        pd.DataFrame: Öneriler tablosu (Ürün, Durum, Öneri, Öncelik)
    """
    recommendations = []
    
    if trends_df.empty:
        return pd.DataFrame()
        
    for _, row in trends_df.iterrows():
        product_name = row['urun_adi']
        trend = row['trend']
        pct_change = row['degisim_yuzde']
        last_sales = row['son_satis']
        
        # Mantık: Satış Hacmi ve Trend Yönüne göre karar ver
        
        # 1. Yükselen Yıldızlar (Yüksek hacim olma potansiyeli + Yükseliş Trendi)
        if 'Yükselişte' in trend:
            action = "Stok Artır & Öne Çıkar"
            reason = "Ürün satışları artış trendinde. Stoksuz kalmamaya dikkat edin."
            priority = "Yüksek"
            
        # 2. Düşüştekiler (Düşüş Trendi)
        elif 'Düşüşte' in trend:
            if last_sales > 1000: # Hala ciro getiriyor ama düşüyor
                action = "Kampanya Düzenle"
                reason = "Satışlar düşüyor ama ürün hala önemli bir gelir kaynağı. Promosyonla canlandırın."
                priority = "Orta"
            else:
                action = "Stok Eritme / İndirim"
                reason = "İlgi azalıyor. Eldeki stoğu nakite çevirmek için indirim yapın."
                priority = "Düşük"
                
        # 3. Stabil ve Yüksek Hacim (Cash Cow)
        elif 'Stabil' in trend and last_sales > 5000: # Eşik değerler parametrik olabilir
            action = "Stok Koru"
            reason = "Düzenli gelir getiren ürün. Rafta her zaman bulundurun."
            priority = "Yüksek"
            
        else:
            action = "Gözlemle"
            reason = "Henüz net bir sinyal yok veya düşük hacimli."
            priority = "Düşük"
            
        recommendations.append({
            "urun_adi": product_name,
            "durum": trend,
            "oneri": action,
            "sebep": reason,
            "oncelik": priority
        })
        
    return pd.DataFrame(recommendations)
