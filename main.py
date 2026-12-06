from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Actes API")

demandes_db = {}
compteur = 1

class Demande(BaseModel):
    nom: str
    prenom: str
    type_acte: str
    commune: Optional[str] = "Djougou"

@app.get("/")
def accueil():
    return {"message": "Bienvenue sur Actes API - Djougou"}

@app.post("/demandes")
def creer_demande(demande: Demande):
    global compteur
    id_demande = compteur
    demandes_db[id_demande] = demande.dict()
    demandes_db[id_demande]["id"] = id_demande
    demandes_db[id_demande]["statut"] = "en_attente"
    compteur += 1
    return demandes_db[id_demande]

@app.get("/demandes")
def lister_demandes():
    return list(demandes_db.values())

@app.get("/demandes/{id_demande}")
def voir_demande(id_demande: int):
    if id_demande in demandes_db:
        return demandes_db[id_demande]
    return {"detail": "Demande non trouvee"}