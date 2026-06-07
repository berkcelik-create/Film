import streamlit as st

st.title("🎬 Film Arama Portalı")

film_adi = st.text_input("Aramak istediğin filmin adını yaz:")

if st.button("Linkleri Bul"):
    if film_adi:
        # Arama linkini oluşturuyoruz
        query = film_adi.replace(" ", "+")
        arama_linki = f"https://www.google.com/search?q={query}+izle+türkçe+dublaj"
        
        st.success(f"'{film_adi}' için sonuçlar hazırlanıyor...")
        st.markdown(f"[Buraya tıklayarak sonuçlara git]({arama_linki})", unsafe_allow_html=True)
    else:
        st.warning("Lütfen bir film adı gir!")
