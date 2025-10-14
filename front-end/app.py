import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Gerenciador de Filmes", page_icon="🍿")

st.title("Gerenciador de filmes")

menu = st.sidebar.radio("Navegação", ["Catálogo", "Adicionar filme", "Atualizar filme", "Deletar filme"])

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

if menu == "Adicionar filme":
    st.subheader("Adicionar Filme ao catálogo")
    titulo = st.text_input("Título do filme")
    genero = st.text_input("Gênero")
    ano = st.number_input("Ano de lançamento", min_value=1900, max_value=2100)
    avaliacao = st.number_input("Avaliação (0 à 10)", min_value=0, max_value=10, step=1)

    if st.button("Salvar"):
        params = {"titulo": titulo,
                  "genero": genero,
                  "ano": ano,
                  "avaliacao": avaliacao}
        response = requests.post(f"{API_URL}/filmes",params=params)
        if response.status_code == 200:
            st.success("FIlme adicionado com sucesso")
        else:
            st.error("Erro ao adicionar o filme")

elif menu == "Atualizar filme":
    st.subheader("Atualizar filme")
    id_filme = st.number_input("ID do filme a atualizar", min_value=1, step=1)
    nova_avaliacao = st.number_input("Nova avaliação", min_value=0.0, max_value=10.0, step=0.1)
    if st.button("Atualizar"):
        dados = {"nova_avaliacao": nova_avaliacao}
        response = requests.put(f"{API_URL}/filmes/{id_filme}", params=dados)

        if response.status_code == 200:
            data = response.json()
            if "erro" in data:
                st.warning(data["erro"])
            else:
                st.success("🎉 Filme atualizado com sucesso!")
        else:
            st.error("Erro ao atualizar filme.")

elif menu == "Deletar filme":
    st.subheader("Deletar Filme")
    id_filme = st.number_input("ID do filme a deletar", min_value=1, step=1)
    
    if st.button("Deletar"):
        response = requests.delete(f"{API_URL}/filmes/{id_filme}")

        if response.status_code == 200:
            data = response.json()
            if "erro" in data:
                 st.warning(data["erro"])
            else:
                st.success("Filme deletado com sucesso!")

        else:
            st.error("Erro ao deletar filme!")
