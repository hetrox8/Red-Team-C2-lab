import sqlite3
import json
from datetime import datetime

class DatabaseTracker:
    def __init__(self):
        self.conn = sqlite3.connect('agent_tracker.db')
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agents (
                id TEXT PRIMARY KEY,
                hostname TEXT,
                first_seen TEXT,
                last_seen TEXT,
                command_count INTEGER
            )
        ''')
        self.conn.commit()
        print("[+] Database tracker ready")
    
    def log_agent(self, agent_id, hostname):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO agents 
            (id, hostname, first_seen, last_seen, command_count)
            VALUES (?, ?, COALESCE((SELECT first_seen FROM agents WHERE id = ?), ?), ?, 
                   COALESCE((SELECT command_count FROM agents WHERE id = ?), 0) + 1)
        ''', (agent_id, hostname, agent_id, datetime.now().isoformat(), 
              datetime.now().isoformat(), agent_id))
        self.conn.commit()
        print(f"[DB] Tracked: {agent_id}")

# Test it
if __name__ == "__main__":
    tracker = DatabaseTracker()
    tracker.log_agent("test-agent", "TEST-PC")
    print("Database working!")
