from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="CRUD API Pesawat")

# Model utama Pesawat
class Pesawat(BaseModel):
    id: str = str(uuid.uuid4())
    maskapai: str
    tipe: str
    kapasitas: int
    tahunProduksi: int
    createdAt: datetime = datetime.now()
    updatedAt: datetime = datetime.now()

# Model khusus untuk PATCH 
class PesawatUpdate(BaseModel):
    maskapai: Optional[str] = None
    tipe: Optional[str] = None
    kapasitas: Optional[int] = None
    tahunProduksi: Optional[int] = None

# Database sementara (in-memory)
db_pesawat: List[Pesawat] = []

# CREATE
@app.post("/pesawat", response_model=Pesawat, status_code=201)
def create_pesawat(pesawat: Pesawat):
    db_pesawat.append(pesawat)
    return pesawat

# READ ALL
@app.get("/pesawat", response_model=List[Pesawat])
def get_all_pesawat():
    return db_pesawat

# READ ONE
@app.get("/pesawat/{id}", response_model=Pesawat)
def get_pesawat(id: str):
    for p in db_pesawat:
        if p.id == id:
            return p
    raise HTTPException(status_code=404, detail="Pesawat tidak ditemukan")

# UPDATE (PATCH)
@app.patch("/pesawat/{id}", response_model=Pesawat)
def update_pesawat(id: str, pesawat_update: PesawatUpdate):
    for idx, p in enumerate(db_pesawat):
        if p.id == id:
            if pesawat_update.maskapai is not None:
                p.maskapai = pesawat_update.maskapai
            if pesawat_update.tipe is not None:
                p.tipe = pesawat_update.tipe
            if pesawat_update.kapasitas is not None:
                p.kapasitas = pesawat_update.kapasitas
            if pesawat_update.tahunProduksi is not None:
                p.tahunProduksi = pesawat_update.tahunProduksi
            p.updatedAt = datetime.now()
            db_pesawat[idx] = p
            return p
    raise HTTPException(status_code=404, detail="Pesawat tidak ditemukan")

# DELETE
@app.delete("/pesawat/{id}")
def delete_pesawat(id: str):
    for idx, p in enumerate(db_pesawat):
        if p.id == id:
            db_pesawat.pop(idx)
            return {"message": f"Pesawat dengan id {id} berhasil dihapus"}
    raise HTTPException(status_code=404, detail="Pesawat tidak ditemukan")