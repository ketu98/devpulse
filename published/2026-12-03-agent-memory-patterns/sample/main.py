import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path

class Memory:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS memory(session TEXT, key TEXT, value TEXT, PRIMARY KEY(session,key))")
    def store(self, session, key, value):
        with self.db:
            self.db.execute("INSERT INTO memory VALUES (?,?,?) ON CONFLICT(session,key) DO UPDATE SET value=excluded.value", (session,key,value))
    def recall(self, session,key):
        row = self.db.execute("SELECT value FROM memory WHERE session=? AND key=?", (session,key)).fetchone()
        return row[0] if row else None

with TemporaryDirectory() as folder:
    path = Path(folder) / "memory.db"
    m = Memory(path)
    m.store("alice","task","research")
    m.store("bob","task","review")
    m.db.close()
    m = Memory(path)
    assert m.recall("alice","task") == "research"
    assert m.recall("bob","task") == "review"
    assert m.recall("unknown","task") is None
    m.db.close()
print("PASS: persistence and session isolation")
