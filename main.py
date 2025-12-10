# main.py — In-memory stablecoin demo with /balances
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Stablecoin - InMemory Demo (balances)")

balances: Dict[str, int] = {}
total_supply = 0

class MintRequest(BaseModel):
    to_wallet: str
    amount: int

class BurnRequest(BaseModel):
    wallet: str
    amount: int

class TransferRequest(BaseModel):
    from_wallet: str
    to_wallet: str
    amount: int

@app.get("/")
def read_root():
    return {"message": "Stablecoin API (in-memory) is running!"}

@app.post("/mint")
def mint(req: MintRequest):
    global total_supply
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="amount must be > 0")
    balances[req.to_wallet] = balances.get(req.to_wallet, 0) + req.amount
    total_supply += req.amount
    return {"status": "minted", "to": req.to_wallet, "amount": req.amount}

@app.post("/burn")
def burn(req: BurnRequest):
    global total_supply
    bal = balances.get(req.wallet, 0)
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="amount must be > 0")
    if bal < req.amount:
        raise HTTPException(status_code=400, detail="insufficient balance")
    balances[req.wallet] = bal - req.amount
    total_supply -= req.amount
    return {"status": "burned", "from": req.wallet, "amount": req.amount}

@app.post("/transfer")
def transfer(req: TransferRequest):
    if req.amount <= 0:
        raise HTTPException(status_code=400, detail="amount must be > 0")
    from_bal = balances.get(req.from_wallet, 0)
    if from_bal < req.amount:
        raise HTTPException(status_code=400, detail="insufficient balance")
    balances[req.from_wallet] = from_bal - req.amount
    balances[req.to_wallet] = balances.get(req.to_wallet, 0) + req.amount
    return {"status": "transferred", "from": req.from_wallet, "to": req.to_wallet, "amount": req.amount}

@app.get("/balance/{wallet}")
def balance(wallet: str):
    return {"wallet": wallet, "balance": balances.get(wallet, 0)}

@app.get("/balances")
def all_balances():
    # returns the whole ledger (useful for testing)
    return {"balances": balances, "total_supply": total_supply}
