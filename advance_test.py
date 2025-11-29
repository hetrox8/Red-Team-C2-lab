import asyncio
import time
from core.c2_server import RedTeamC2

class InteractiveC2(RedTeamC2):
    async def interactive_mode(self):
        """Interactive command mode"""
        print("\n🎮 INTERACTIVE MODE ACTIVATED")
        print("Commands: list, send <agent_id> <command>, quit")
        
        while True:
            try:
                user_input = input("\nC2> ").strip()
                
                if user_input == 'quit':
                    break
                elif user_input == 'list':
                    agents = self.list_agents()
                    print(f"Connected agents: {agents}")
                elif user_input.startswith('send '):
                    parts = user_input.split(' ', 2)
                    if len(parts) == 3:
                        agent_id, command = parts[1], parts[2]
                        if agent_id in self.agents:
                            await self.send_command(agent_id, {'cmd': command})
                            print(f"✅ Command sent to {agent_id}")
                        else:
                            print(f"❌ Agent {agent_id} not found")
                    else:
                        print("❌ Usage: send <agent_id> <command>")
                else:
                    print("❌ Unknown command")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")

async def main():
    print("🚀 Interactive C2 Server Starting...")
    
    c2 = InteractiveC2()
    
    # Start server
    server_task = asyncio.create_task(c2.start_server())
    
    # Wait a bit for agents to connect
    await asyncio.sleep(3)
    
    # Start interactive mode
    await c2.interactive_mode()
    
    # Cleanup
    server_task.cancel()

if __name__ == "__main__":
    asyncio.run(main())