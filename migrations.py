from lnbits.db import get_db_wrapper as db

def create_tables():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS dlc_plugin_contracts (
                id TEXT PRIMARY KEY, wallet_id TEXT NOT NULL, counterparty TEXT NOT NULL,
                amount_sat INTEGER NOT NULL, oracle_url TEXT NOT NULL, outcome TEXT,
                status TEXT DEFAULT 'pending', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (wallet_id) REFERENCES lnbits_wallets (id)
            )
        """)