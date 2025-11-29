#!/usr/bin/env python3
"""
Red Team C2 Framework - Main Launcher
"""

import asyncio
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.c2_server import RedTeamC2

async def main():
    print("🚀 Red Team C2 Framework Starting...")
    print("=" * 50)
    
    c2 = RedTeamC2(host='0.0.0.0', port=8443)
    
    try:
        await c2.start_server()
    except KeyboardInterrupt:
        print("\n[!] Server stopped by user")
    except Exception as e:
        print(f"[-] Server error: {e}")

if __name__ == "__main__":
    asyncio.run(main())