import pandas as pd
import os

def load_data(file_path):
    """
    CSV veya Excel dosyasını okur ve Pandas DataFrame'e çevirir.
    
    Args:
        file_path (str): Dosya yolu
        
    Returns:
        pd.DataFrame: Yüklenen veri
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dosya bulunamadı: {file_path}")
    
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(file_path)
        else:
            raise ValueError("Desteklenmeyen dosya formatı. Sadece .csv ve .xlsx desteklenir.")
            
        # Sütun isimlerini standartlaştır (küçük harf, boşluklar yerine _)
        df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
        
        # Tarih sütununu datetime formatına çevir
        if 'tarih' in df.columns:
            df['tarih'] = pd.to_datetime(df['tarih'])
            
        return df
        
    except Exception as e:
        raise Exception(f"Veri yüklenirken hata oluştu: {str(e)}")
