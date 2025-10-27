from lnbits.db import get_db_wrapper as db
from migrations import create_tables

create_tables()  # Appel auto à l'init

def get_contract(cid: str) -> dict:
    row = db().fetchone("SELECT * FROM dlc_plugin_contracts WHERE id = ?", (cid,))
    return dict(row) if row else None

def create_contract(wallet_id: str, counterparty: str, amount_sat: int, oracle_url: str) -> str:
    cid = db().insert_return_id(
        "INSERT INTO dlc_plugin_contracts (id, wallet_id, counterparty, amount_sat, oracle_url) VALUES (?, ?, ?, ?, ?)",
        (db().uuid4(), wallet_id, counterparty, amount_sat, oracle_url)
    )
    return cid

def update_outcome(cid: str, outcome: str):
    db().execute("UPDATE dlc_plugin_contracts SET outcome = ?, status = 'executed' WHERE id = ?", (outcome, cid))