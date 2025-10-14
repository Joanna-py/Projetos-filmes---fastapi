from fastapi import FastAPI
import funcao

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
    filmes = funcao.listar_movies()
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
    funcao.criar_filme(titulo, genero, ano, avaliacao)
    return {"mensagem": "Filme adicionado com sucesso!"}

@app.put("/filmes/{id_filme}")
def atualizar_filme(id_filme: int, nova_avaliacao: float):
    filme = funcao.buscar_movie(id_filme)
    if filme:
        funcao.atualizar_movies(id_filme, nova_avaliacao)
        return {"mensagem": "Filme atualizado com sucesso"}
    else:
        return {"erro": "Filme não encontrado"}
    

@app.delete("/filmes/{id_filme}")
def deletar_filme(id_filme: int):
    filme = funcao.buscar_movie(id_filme)
    if filme:
        funcao.deletar_filme(id_filme)
        return {"mensagem": "Filme deletado com sucesso!"}
    else:
        return {"erro": "Filme não encontrado!"}
    