import streamlit as st
import sys
import os

# Add parent directory to path so we can import from core, models, etc.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import plotly.express as px
from app.config import DATA_DIR

st.set_page_config(
    page_title="LunetAI Forecasting",
    layout="wide",
    initial_sidebar_state="expanded"
)

def style_app():
    # Premium Dark Theme CSS
    st.markdown("""
    <style>
        /* TEMEL AYARLAR */
        .stApp {
            background-color: #0F1116;
            color: #FFFFFF; /* Gri yerine tam beyaz */
        }
        
        /* STREAMLIT VARSAYILAN HEADER GİZLEME */
        header[data-testid="stHeader"] {
            background-color: transparent !important;
            display: none;
        }
        
        /* SIDEBAR TASARIMI */
        section[data-testid="stSidebar"] {
            background-color: #161B22;
            border-right: 1px solid #00F0FF; /* Kenarlık Turkuaz */
        }
        
        /* SIDEBAR GENEL YAZILAR */
        section[data-testid="stSidebar"] * {
            color: #E0FCFF !important; /* Hafif Turkuazımsı beyaz */
        }
        
        /* METRİK KARTLARI */
        div[data-testid="stMetric"] {
            background-color: #161B22;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #30363D;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.1); /* Turkuaz Glow */
        }
        div[data-testid="stMetricLabel"] {
            color: #00F0FF !important; /* Etiketler Turkuaz */
            font-size: 0.9rem;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #FFFFFF !important; /* Değerler Beyaz */
            font-weight: 700;
        }
        
        /* TABLO TASARIMI */
        div[data-testid="stDataFrame"] {
            border: 1px solid #30363D;
        }
        thead tr th {
            background-color: #161B22 !important;
            color: #00F0FF !important; /* Tablo Başlıkları Turkuaz */
        }
        
        /* GENEL BAŞLIKLAR */
        h1, h2, h3, h4, h5 {
            color: #00F0FF !important; /* Tüm Başlıklar Turkuaz */
            font-family: 'Inter', sans-serif;
            letter-spacing: -0.5px;
            text-shadow: 0 0 10px rgba(0, 240, 255, 0.3);
        }
        
        /* RADIO BUTONLARI (Navigasyon) */
        .stRadio > label {
            color: #00F0FF !important;
        }
        div[role="radiogroup"] > label {
             color: #FFFFFF !important;
        }
        div[role="radiogroup"] > label:hover {
            color: #00F0FF !important;
        }
        
        /* BUTONLAR vs */
        button {
            border-color: #00F0FF !important;
            color: #00F0FF !important;
        }
        button:hover {
            background-color: #00F0FF !important;
            color: #000000 !important;
        }
        
        /* HR ÇİZGİSİ */
        hr {
            margin: 2em 0;
            border-color: #00F0FF;
            opacity: 0.2;
        }
    </style>
    """, unsafe_allow_html=True)

def main():
    style_app()
    # Sayfa yapısı ve stil yüklendikten sonra başlık
    st.title("LunetAI Forecasting")
    st.markdown("#### KOBİ Satış Karar Destek Sistemi")
    
    st.sidebar.title("Navigasyon")
    page = st.sidebar.radio("Sayfalar", ["Genel Bakış", "Veri Yönetimi", "Trend Analizi", "Karar Destek"])

    if page == "Genel Bakış":
        st.write("### Yönetim Paneli")
        
        # Veri Yükleme
        data_path = os.path.join(DATA_DIR, "sample", "sample_sales.csv")
        
        if 'uploaded_data' in st.session_state:
            df = st.session_state['uploaded_data']
            st.success("Veri kaynağı aktif: Kullanıcı Verisi")
        else:
            try:
                from core.data_loader import load_data
                df = load_data(data_path)
                st.info("Veri kaynağı aktif: Numune Veri")
            except Exception as e:
                st.error(f"Veri yükleme hatası: {e}")
                df = pd.DataFrame()

        if not df.empty:
            from core.analyzer import calculate_kpis, get_sales_over_time, get_category_performance
            from core.forecaster import forecast_next_period
            
            kpis = calculate_kpis(df)
            
            # KPI Kartları
            col1, col2, col3 = st.columns(3)
            col1.metric("Toplam Ciro", f"{kpis['total_sales']:,.2f} ₺")
            col2.metric("Satış Adeti", f"{kpis['total_quantity']:,}")
            col3.metric("Ürün Kalemi", kpis['unique_products'])
            
            st.markdown("---")
            
            # Grafikler
            col_graph1, col_graph2 = st.columns([2, 1])
            
            with col_graph1:
                st.subheader("Satış Performansı ve Tahmin")
                sales_over_time = get_sales_over_time(df, period='M')
                
                if not sales_over_time.empty:
                    # Tahmin Ekle
                    forecast = forecast_next_period(df, period='M', horizon=3)
                    
                    # Gerçek veriyi çiz
                    fig_sales = px.line(sales_over_time, x='tarih', y='toplam_satis', 
                                        markers=True, title='Aylık Ciro ve Gelecek Tahmini',
                                        template='plotly_dark') # DARK TEMPLATE
                    
                    # Grafik Arkaplanını Şeffaf Yap
                    fig_sales.update_layout(
                        paper_bgcolor="#0F1116",
                        plot_bgcolor="#0F1116",
                        font=dict(color="#FFFFFF")
                    )

                    # Tahmin verisini ekle (Kesikli çizgi)
                    if not forecast.empty:
                        fig_sales.add_scatter(x=forecast['tarih'], y=forecast['tahmin'], 
                                              mode='lines+markers', name='Tahmin', 
                                              line=dict(dash='dot', color='#FF6B6B'))
                    
                    fig_sales.update_layout(xaxis_title="Dönem", yaxis_title="Tutar (TL)", legend_title="Veri Tipi")
                    st.plotly_chart(fig_sales, use_container_width=True)
                else:
                    st.info("Grafik oluşturmak için yeterli veri yok.")
            
            with col_graph2:
                st.subheader("Kategori Dağılımı")
                cat_perf = get_category_performance(df)
                if not cat_perf.empty:
                    fig_pie = px.pie(cat_perf, values='ciro', names='kategori', 
                                     title='Kategori Bazlı Ciro', hole=0.4,
                                     template='plotly_dark') # DARK TEMPLATE
                    
                    fig_pie.update_layout(
                        paper_bgcolor="#0F1116",
                        plot_bgcolor="#0F1116",
                        font=dict(color="#FFFFFF")
                    )
                    st.plotly_chart(fig_pie, use_container_width=True)
                else:
                    st.info("Kategori verisi bulunamadı.")

            st.markdown("---")
            st.subheader("Son İşlem Kayıtları")
            st.dataframe(df.tail(10), use_container_width=True)

    elif page == "Veri Yönetimi":
        st.write("### Veri Seti Yükleme")
        uploaded_file = st.file_uploader("İşlenecek dosyayı seçin (CSV veya Excel)", type=["csv", "xlsx"])
        
        if uploaded_file:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
                if 'tarih' in df.columns:
                    df['tarih'] = pd.to_datetime(df['tarih'])

                st.session_state['uploaded_data'] = df
                st.success(f"Dosya işlendi: {uploaded_file.name}")
                st.dataframe(df.head())
                
            except Exception as e:
                st.error(f"Dosya okuma hatası: {e}")

    elif page == "Trend Analizi":
        st.write("### Ürün Trend Raporu")
        
        if 'uploaded_data' in st.session_state:
            df = st.session_state['uploaded_data']
        else:
            from core.data_loader import load_data
            df = load_data(os.path.join(DATA_DIR, "sample", "sample_sales.csv"))
            
        if not df.empty:
            from core.analyzer import analyze_trends
            trends = analyze_trends(df)
            
            st.write("Dönemsel Performans Tablosu")
            
            def color_trend(val):
                if 'Yükseliş' in val: return 'color: green'
                if 'Düşüş' in val: return 'color: red'
                return 'color: black'

            st.dataframe(trends.style.applymap(color_trend, subset=['trend']))
            
            rising = trends[trends['trend'].str.contains('Yükseliş', na=False)]
            if not rising.empty:
                st.success(f"Dikkat Çekenler: {len(rising)} ürün yükseliş ivmesinde.")
            
    elif page == "Karar Destek":
        st.write("### Aksiyon Önerileri")
        
        if 'uploaded_data' in st.session_state:
            df = st.session_state['uploaded_data']
        else:
            from core.data_loader import load_data
            df = load_data(os.path.join(DATA_DIR, "sample", "sample_sales.csv"))
            
        if not df.empty:
            from core.analyzer import analyze_trends
            from core.recommender import generate_recommendations
            
            trends = analyze_trends(df)
            recs = generate_recommendations(trends)
            
            if not recs.empty:
                priority_order = {"Yüksek": 0, "Orta": 1, "Düşük": 2}
                recs['sort_key'] = recs['oncelik'].map(priority_order)
                recs = recs.sort_values('sort_key').drop('sort_key', axis=1)
                
                st.info("Sistem analitiğine dayalı karar destek çıktıları:")
                
                for _, row in recs.iterrows():
                    p_text = row['oncelik']
                    
                    with st.expander(f"{row['urun_adi']} - [{p_text}] - {row['oneri']}", expanded=(p_text == "Yüksek")):
                        st.write(f"**Durum:** {row['durum']}")
                        st.write(f"**Gerekçe:** {row['sebep']}")
            else:
                st.warning("Analiz sonucunda özel bir aksiyon önerisi oluşmadı.")
        else:
            st.warning("Veri bulunamadı.")



if __name__ == "__main__":
    main()
