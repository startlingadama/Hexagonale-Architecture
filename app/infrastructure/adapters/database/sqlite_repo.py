from typing import List
from app.domain.entities.financial import Transaction, Account
from app.application.ports.interfaces import TransactionRepositoryPort
import sqlite3
import json

class SQLiteTransactionRepository(TransactionRepositoryPort):
    def __init__(self, db_path: str = "financial.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                amount REAL,
                type TEXT,
                date TEXT,
                description TEXT,
                account_id TEXT
            )
        ''')
        conn.commit()
        conn.close()

    async def save(self, transaction: Transaction) -> Transaction:
        # Note: Using async-compatible abstractions like aiosqlite in production
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO transactions (id, amount, type, date, description, account_id)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            transaction.id,
            transaction.amount,
            transaction.type,
            transaction.date.isoformat(),
            transaction.description,
            "1" # Defaulting for demo
        ))
        conn.commit()
        conn.close()
        return transaction

    async def get_by_account_id(self, account_id: str) -> List[Transaction]:
        pass # Incomplete for brevity
