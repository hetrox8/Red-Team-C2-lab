import asyncio
import ssl
import json
from datetime import datetime

class RedTeamC2:
    def __init__(self, host='127.0.0.1', port=8443):
        self.host = host
        self.port = port
        self.agents = {}

    async def handle_agent(self, reader, writer):
        try:
            handshake = await asyncio.wait_for(reader.read(512), timeout=5.0)
            agent_info = json.loads(handshake.decode())
            agent_id = agent_info.get('agent_id', 'unknown')

            self.agents[agent_id] = {
                'writer': writer,
                'reader': reader,
                'last_seen': datetime.now(),
                'active': True
            }

            print(f"[+] Agent {agent_id} connected")
            await self.send_single_command(agent_id, {'cmd': 'whoami'})

            writer.close()
            await writer.wait_closed()

        except Exception as e:
            print(f"[-] Agent error: {e}")
            try:
                writer.close()
                await writer.wait_closed()
            except:
                pass

    async def send_single_command(self, agent_id, command):
        if agent_id in self.agents:
            writer = self.agents[agent_id]['writer']
            try:
                message = json.dumps(command).encode()
                writer.write(message)
                await writer.drain()

                response = await asyncio.wait_for(
                    self.agents[agent_id]['reader'].read(1024),
                    timeout=10.0
                )

                result = json.loads(response.decode())
                print(f"[+] Command result: {result}")

            except asyncio.TimeoutError:
                print(f"[-] Timeout for {agent_id}")
            except Exception as e:
                print(f"[-] Command error: {e}")

    async def start_server(self):
        ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.load_cert_chain('server.crt', 'server.key')

        server = await asyncio.start_server(
            self.handle_agent,
            self.host,
            self.port,
            ssl=ssl_context
        )

        print(f"[+] C2 Server listening on {self.host}:{self.port}")
        print("[+] Minimal resource usage")

        async with server:
            await server.serve_forever()

async def main():
    print("Starting C2 Server...")
    c2 = RedTeamC2()
    await c2.start_server()

if __name__ == "__main__":
    asyncio.run(main())
