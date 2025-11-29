import asyncio
from core.c2_server import RedTeamC2

class AdvancedC2(RedTeamC2):
    def __init__(self):
        super().__init__()
        self.command_queue = asyncio.Queue()
    
    async def interactive_mode(self):
        print("\nInteractive Mode - Type commands:")
        while True:
            cmd = input("C2> ").strip()
            if cmd == 'quit':
                break
            elif cmd == 'agents':
                print(f"Connected agents: {list(self.agents.keys())}")
            elif cmd.startswith('cmd '):
                # Send command to all agents
                command_text = cmd[4:]
                for agent_id in self.agents:
                    await self.send_single_command(agent_id, {'cmd': command_text})