#!/usr/bin/env python3
"""
Ultra Lightweight Test - Zero Lag
"""

import socket
import ssl
import json
import time

def ultra_light_test():
    """Single connection test - minimal resources"""
    print("🕊️  ULTRA LIGHT TEST - Zero Lag")
    
    try:
        # One-time connection
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        ssl_sock = context.wrap_socket(sock, server_hostname='localhost')
        ssl_sock.settimeout(5)
        
        print("[+] Connecting to C2...")
        ssl_sock.connect(('localhost', 8443))
        
        # Send test data
        test_data = {'agent_id': 'ULTRA-LIGHT-TEST', 'test': True}
        ssl_sock.send(json.dumps(test_data).encode())
        
        print("[✅] SUCCESS: Connected to C2 server!")
        print("[ℹ️ ] System is working - closing connection to save resources")
        
        ssl_sock.close()
        return True
        
    except Exception as e:
        print(f"[❌] FAILED: {e}")
        return False

if __name__ == "__main__":
    ultra_light_test()