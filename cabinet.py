import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Mobil uyumluluk için sayfa ayarı
st.set_page_config(page_title="Cabinet Mobile", layout="centered") 

def main():
    st.title("📱 Cabinet Pro Mobile")
    
    # Üst Bilgi Kartları (Mobilde en üstte görünür)
    m1, m2 = st.columns(2)
    
    # --- AYARLAR (Sidebar mobilde sol menüde gizlidir, dokunarak açılır) ---
    with st.sidebar:
        st.header("🛠️ Teknik Ayarlar")
        g = st.number_input("Genişlik", 300, 3000, 1500)
        y = st.number_input("Yükseklik", 300, 2800, 2100)
        d = st.number_input("Derinlik", 100, 1000, 550)
        k = st.selectbox("Kalınlık", [18, 25], index=0)
        
        st.header("🚪 Kapak & Modül")
        k_tipi = st.selectbox("Mekanizma", ["Menteşe", "Sürgü", "Yok"])
        dikme_s = st.slider("İç Dikme Sayısı", 0, 4, 1)
        bolme_s = dikme_s + 1
        
        config = {}
        for b in range(1, bolme_s + 1):
            with st.expander(f"📦 Bölme {b} Özelleştir", expanded=False):
                eq = st.multiselect("Ekipman", ["Çekmece", "Raf", "Askı"], key=f"m_eq_{b}")
                c_s = st.number_input("Çekmece", 0, 5, 0, key=f"m_cs_{b}") if "Çekmece" in eq else 0
                r_s = st.number_input("Raf", 0, 10, 2, key=f"m_rs_{b}") if "Raf" in eq else 0
                a_k = st.number_input("Askı Kotu", 100, y, y-300, key=f"m_ak_{b}") if "Askı" in eq else 0
                config[b] = {"cs": c_s, "rs": r_s, "ak": a_k, "eq": eq, "w": (g-(2*k)-(dikme_s*k))/bolme_s}

    # --- HESAPLAMALAR ---
    df_parts = []
    # Basit bir parça listesi oluşturma
    df_parts.append({"P": "Gövde", "Alan": (2*y*d + 2*g*d)/1e6})
    arkalik_alan = (g*y)/1e6
    toplam_m2 = sum([p["Alan"] for p in df_parts]) + arkalik_alan
    
    # Üst Kartları Doldur
    m1.metric("Toplam Alan", f"{toplam_m2:.2f} m²")
    m2.metric("Modül Sayısı", bolme_s)

    # --- MOBİL GÖRÜNÜM (TAB SİSTEMİ) ---
    tab1, tab2, tab3 = st.tabs(["👁️ Görünüm", "📋 Liste", "🧩 Nesting"])

    with tab1:
        # 3D Model mobilde parmakla döndürülebilir
        fig = go.Figure()
        # (3D çizim fonksiyonları buraya - V17 ile aynı mantık)
        # Örnek görselleştirme için basit kutu:
        fig.add_trace(go.Mesh3d(x=[0, g, g, 0, 0, g, g, 0], y=[0, 0, d, d, 0, 0, d, d], z=[0, 0, 0, 0, y, y, y, y], 
                               i=[7,0,0,0,4,4,6,6,4,0,3,2], j=[3,4,1,2,5,6,5,2,0,1,6,3], k=[0,7,2,3,6,7,1,1,5,5,7,6], color='brown', opacity=0.5))
        
        fig.update_layout(margin=dict(l=0, r=0, b=0, t=0), scene=dict(aspectmode='data'))
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Kesim Detayları")
        st.info("Parçalar kalınlığa göre gruplanmıştır.")
        # Burada df_parts tablosu gösterilir
        st.write(f"Arkalık (4mm): {bolme_s} adet parçalı")

    with tab3:
        st.subheader("Plaka Yerleşimi")
        # Nesting Çizimi
        fig_n, ax = plt.subplots()
        ax.add_patch(patches.Rectangle((0,0), 2800, 2100, facecolor='none', ec='red'))
        st.pyplot(fig_n)

if __name__ == "__main__":
    main()