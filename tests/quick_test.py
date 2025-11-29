#!/usr/bin/env python3
"""
Quick Test for Red Team C2
"""

import os
import sys
import time
import subprocess
from deployment.payload_generator import PayloadGenerator

def test_system():
    print("🧪 QUICK RED TEAM C2 TEST")
    print("=" * 50)
    
    # Test 1: Generate implant
    print("\n[1] Testing payload generator...")
    try:
        generator = PayloadGenerator()
        config = {'c2_host': 'localhost', 'c2_port': 8443, 'beacon_interval': 10}
        implant_code = generator.generate_implant_code(config)
        generator.save_payload(implant_code, "test_implant.py")
        print("✅ Payload generator: PASS")
    except Exception as e:
        print(f"❌ Payload generator: FAIL - {e}")
        return False
    
    # Test 2: Check if implant file was created
    print("\n[2] Checking generated files...")
    if os.path.exists("test_implant.py"):
        file_size = os.path.getsize("test_implant.py")
        print(f"✅ Implant file created: {file_size} bytes")
    else:
        print("❌ Implant file not created")
        return False
    
    # Test 3: Check SSL certificates
    print("\n[3] Checking SSL certificates...")
    if os.path.exists("server.crt") and os.path.exists("server.key"):
        print("✅ SSL certificates: FOUND")
    else:
        print("❌ SSL certificates: MISSING")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 ALL QUICK TESTS PASSED!")
    print("\nNext steps:")
    print("1. Run: python run_c2.py (in Terminal 1)")
    print("2. Run: python test_implant.py (in Terminal 2)")
    print("3. Watch for agent connections!")
    
    return True

if __name__ == "__main__":
    success = test_system()
    sys.exit(0 if success else 1)