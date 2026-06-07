import streamlit as st
import requests

# TMDB API anahtarını buraya yapıştır
TMDB_API_KEY = "BURAYA_API_ANAHTARINI_YAZ"

st.set_page_config(page_title="Film Arama Pro", layout="wide")
st.title("🎬 Pro Film & Dublaj Arama Motoru")

film_adi = st.text_input("Film adını girin:")

if film_adi:
    # TMDB üzerinden film bilgilerini çek
    url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={film_adi}&language=tr-TR"
    response = requests.get(url).json()

    if response['results']:
        col1, col2 = st.columns([1, 2])
        film = response['results'][0] # En alakalı sonuç
        
        with col1:
            if film['poster_path']:
                st.image(f"https://image.tmdb.org/t/p/w500{film['poster_path']}")
        
        with col2:
            st.header(film['title'])
            st.write(f"**Özet:** {film['overview']}")
            st.write(f"**Yayın Tarihi:** {film['release_date']}")
            st.write(f"**IMDB Puanı:** {film['vote_average']}")
            
            # Dinamik Arama Linki
            arama_linki = f"https://www.google.com/search?q={film['title'].replace(' ', '+')}+izle+türkçe+dublaj"
            st.link_button("🚀 İzleme Linklerini Bul (Google)", arama_linki)
    else:
        st.error("Film bulunamadı!")
