import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Gerenciador de Filmes", page_icon="🍿")

st.title("Gerenciador de filmes")

menu = st.sidebar.radio("Navegação", ["Catálogo"])

if menu == "Catálogo":
    st.subheader("Filmes")
    response = requests.get(f"{API_URL}/catalogo")
    if response.status_code == 200:
        filmes = response.json().get("filmes", [])
        if filmes:
            for filme in filmes:
                st.write(f"{filme['titulo']} - {filme['ano']} - {filme['genero']} - 🌟{filme['avaliacao']}")
        else:
            st.info("Nenhum filme encontrado.")