from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI(
    title="Bella Tavola API",
    description="API do restaurante Bella Tavola",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "restaurante": "Bella Tavola",
        "mensagem": "Bem-vindo à nossa API"
    }


pratos = [
    {"id": 1, "nome": "Margheritaa", "categoria": "pizza", "preco": 45.0,
     "ingredientes": "Farinha de trigo, Água, Fermento biológico, Sal, Azeite de oliva, Molho de tomate, Mussarela fresca, Manjericão fresco", "disponivel": True},

    {"id": 2, "nome": "Carbonara", "categoria": "massa", "preco": 52.0,
     "ingredientes": "Espaguete, Ovos, Queijo parmesão, Pancetta ou bacon, Pimenta-do-reino, Sal", "disponivel": True},

    {"id": 3, "nome": "Lasanha Bolonhesa", "categoria": "massa", "preco": 58.0,
     "ingredientes": "Massa de lasanha, Carne moída, Molho de tomate, Cebola, Alho, Queijo mussarela, Queijo parmesão, Molho branco, Sal", "disponivel": False},

    {"id": 4, "nome": "Tiramisù", "categoria": "sobremesa", "preco": 28.0,
     "ingredientes": "Biscoito champagne, Café, Queijo mascarpone, Ovos, Açúcar, Cacau em pó", "disponivel": True},

    {"id": 5, "nome": "Quattro Stagioni", "categoria": "pizza", "preco": 49.0,
     "ingredientes": "Farinha de trigo, Água, Fermento biológico, Sal, Azeite de oliva, Molho de tomate, Mussarela, Presunto, Champignon, Alcachofra, Azeitonas", "disponivel": True},

    {"id": 6, "nome": "Panna Cotta", "categoria": "sobremesa", "preco": 24.0,
     "ingredientes": "Creme de leite fresco, Açúcar, Baunilha, Gelatina incolor, Calda de frutas vermelhas", "disponivel": True}
]

@app.get("/pratos")
async def listar_pratos(
    categoria: Optional[str] = None,
    preco_maximo: Optional[float] = None,
    apenas_disponiveis: bool = False
):
    resultado = pratos

    if categoria:
        resultado = [p for p in resultado if p["categoria"] == categoria]

    if preco_maximo:
        resultado = [p for p in resultado if p["preco"] <= preco_maximo]
        
    if apenas_disponiveis:
        resultado = [p for p in resultado if p["disponivel"]]

    return resultado


@app.get("/pratos/{prato_id}")
async def buscar_prato(prato_id: int, formato: str = "completo"):
    for prato in pratos:
        if prato["id"] == prato_id:
            if formato == "resumido":
                return {"nome": prato["nome"], "preco": prato["preco"]}
            return prato
    return {"mensagem": "Prato não encontrado"}

@app.get("/pratos/{prato_id}/detalhes")
async def detalhes_prato(prato_id: int, incluir_ingredientes: bool = False):
    for prato in pratos:
        if prato["id"] == prato_id:
            if incluir_ingredientes:
                return {**prato, "ingredientes": ["...lista..."]}
            return prato
    return {"mensagem": "Prato não encontrado"}

class PratoInput(BaseModel):
    nome: str
    categoria: str
    preco: float
    disponivel: bool = True  # valor padrão

@app.post("/pratos")
async def criar_prato(prato: PratoInput):
    novo_id = max(p["id"] for p in pratos) + 1
    novo_prato = {"id": novo_id, **prato.model_dump()}
    pratos.append(novo_prato)
    return novo_prato