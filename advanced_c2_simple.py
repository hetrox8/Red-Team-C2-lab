import asyncio
import json
import sqlite3
from datetime import datetime

class AdvancedC2Simple:
    def __init__(self, host='0.0.0.0', port=8443):
        self.host = host
        self.port = port
        self.agents = {}
        self.setup_database()
    
    def setup_database(self):
        self.conn = sqlite3.connect('c2_database.db', check_same_thread=False)
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agents (
                id TEXT PRIMARY KEY,
                hostname TEXT,
                os TEXT,
                first_seen TEXT,
                last_seen TEXT,
                status TEXT
            )
        ''')
        self.conn.commit()
        print("[+] Database initialized")
    
    async def handle_agent(self, reader, writer):
        try:
            data = await reader.read(1024)
            if not data:
                return
                
            agent_info = json.loads(data.decode())
            agent_id = agent_info.get('agent_id', 'unknown')
            hostname = agent_info.get('hostname', 'Unknown')
            
            self.agents[agent_id] = {
                'writer': writer,
                'reader': reader,
                'info': agent_info,
                'active': True
            }
            
            # Update database
            cursor = self.conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO agents 
                (id, hostname, os, first_seen, last_seen, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                agent_id,
                hostname,
                agent_info.get('os', 'Unknown'),
                datetime.now().isoformat(),
                datetime.now().isoformat(),
                'Active'
            ))
            self.conn.commit()
            
            print(f"[+] Agent connected: {agent_id} ({hostname})")
            
            # Send welcome command
            welcome_cmd = {'cmd': 'whoami'}
            writer.write(json.dumps(welcome_cmd).encode())
            await writer.drain()
            
            # Wait for response
            response_data = await reader.read(1024)
            if response_data:
                response = json.loads(response_data.decode())
                print(f"[+] Response: {response}")
            
        except Exception as e:
            print(f"[-] Agent error: {e}")
        finally:
            try:
                writer.close()
                await writer.wait_closed()
            except:
                pass
    
    async def start_server(self):
        server = await asyncio.start_server(
            self.handle_agent,
            self.host,
            self.port
        )
        
        print(f"[+] Advanced C2 Server on {self.host}:{self.port}")
        print("[+] Database tracking enabled")
        print("[+] Ready for connections...")
        
        async with server:
            await server.serve_forever()

async def main():
    print("ADVANCED C2 SERVER WITH DATABASE")
    print("FOR AUTHORIZED TESTING ONLY")
    c2 = AdvancedC2Simple()
    await c2.start_server()

if __name__ == "__main__":
    asyncio.run(main())
