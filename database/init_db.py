import sqlite3

conn = sqlite3.connect("database/messages.db")

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS etf_flows (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    net_inflow REAL,
    created_at TEXT
)
""")

conn.commit()
conn.close()

print("etf_flows created")
