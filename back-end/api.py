from fastapi import FastAPI
import funcoes

app = FastAPI(title="Gerenciador de Filmes")

#GET = pegar/listar
#POST = enviar/cadastrar
#PUT = atualizar

@app.get("/")
def home():
    return {
        "mensagem":"Bom dia, quero café."
    }

@app.get("/catalogo")
def catalogo():
    filmes = funcoes.listar_movies()
    lista = []
    for filme in filmes:
        lista.append({
            "id": filme[0], 
            "titulo": filme[1],
            "genero": filme[2],
            "ano": filme[3],
            "avaliacao": filme[4]
        })
    return {"filmes": lista}

@app.post("/filmes")
def adicionar_filme(titulo: str, genero: str, ano: int, avaliacao: float):
    funcoes.criar_filme(titulo, genero, ano, avaliacao)
    return {"mensagem": "Filme adicionado com sucesso!"}