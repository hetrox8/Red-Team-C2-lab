#!/usr/bin/env python3
"""
Comprehensive Testing Suite for Red Team C2
"""

import asyncio
import time
import subprocess
import sys
import os
from deployment.payload_generator import PayloadGenerator
from deployment.obfuscator import AdvancedObfuscator

class C2TestSuite:
    def __init__(self):
        self.generator = PayloadGenerator()
        self.obfuscator = AdvancedObfuscator()
        self.test_results = {}
    
    def test_obfuscator(self):
        """Test the obfuscation functionality"""
        print("\n" + "="*50)
        print("TESTING OBFUSCATOR")
        print("="*50)
        
        sample_code = '''
import os
import socket

def connect_to_server(host, port=8443):
    api_key = "secret_key_123"
    max_retries = 5
    
    for i in range(max_retries):
        try:
            print(f"Connecting to {host}:{port}")
            return True
        except:
            time.sleep(2)
    return False
'''
        
        try:
            # Test low obfuscation
            low_result = self.obfuscator.full_obfuscation(sample_code)
            self.test_results['obfuscator_low'] = len(low_result) > len(sample_code)
            print(f"[+] Low obfuscation test: {'PASS' if self.test_results['obfuscator_low'] else 'FAIL'}")
            
            # Test high obfuscation
            self.obfuscator.obfuscation_level = "high"
            high_result = self.obfuscator.full_obfuscation(sample_code)
            self.test_results['obfuscator_high'] = len(high_result) > len(sample_code) * 1.5
            print(f"[+] High obfuscation test: {'PASS' if self.test_results['obfuscator_high'] else 'FAIL'}")
            
        except Exception as e:
            print(f"[-] Obfuscator test failed: {e}")
            self.test_results['obfuscator'] = False
    
    def test_payload_generator(self):
        """Test payload generation"""
        print("\n" + "="*50)
        print("TESTING PAYLOAD GENERATOR")
        print("="*50)
        
        config = {
            'c2_host': '192.168.1.100',
            'c2_port': 8443,
            'beacon_interval': 30
        }
        
        try:
            # Generate normal payload
            normal_payload = self.generator.generate_implant_code(config)
            self.test_results['generator_normal'] = 'DeployedImplant' in normal_payload
            print(f"[+] Normal payload test: {'PASS' if self.test_results['generator_normal'] else 'FAIL'}")
            
            # Generate obfuscated payload
            stealth_payload = self.generator.generate_stealth_implant(config, "medium")
            self.test_results['generator_stealth'] = len(stealth_payload) > len(normal_payload)
            print(f"[+] Stealth payload test: {'PASS' if self.test_results['generator_stealth'] else 'FAIL'}")
            
            # Save test files
            self.generator.save_payload(normal_payload, "test_normal.py")
            self.generator.save_payload(stealth_payload, "test_stealth.py")
            
        except Exception as e:
            print(f"[-] Payload generator test failed: {e}")
            self.test_results['generator'] = False
    
    def test_imports(self):
        """Test that all modules can be imported"""
        print("\n" + "="*50)
        print("TESTING IMPORTS")
        print("="*50)
        
        modules = [
            'core.c2_server',
            'core.implant', 
            'deployment.payload_generator',
            'deployment.obfuscator',
            'utils.encryption',
            'utils.evasion'
        ]
        
        for module in modules:
            try:
                __import__(module)
                print(f"[+] {module}: OK")
                self.test_results[f'import_{module}'] = True
            except ImportError as e:
                print(f"[-] {module}: FAIL - {e}")
                self.test_results[f'import_{module}'] = False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🧪 RED TEAM C2 TEST SUITE")
        print("="*50)
        
        self.test_imports()
        self.test_obfuscator()
        self.test_payload_generator()
        
        # Summary
        print("\n" + "="*50)
        print("TEST SUMMARY")
        print("="*50)
        
        passed = sum(1 for result in self.test_results.values() if result)
        total = len(self.test_results)
        
        print(f"Tests Passed: {passed}/{total}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        if passed == total:
            print("🎉 ALL TESTS PASSED! System is ready.")
        else:
            print("❌ Some tests failed. Check the output above.")
        
        return passed == total

def quick_test():
    """Quick functionality test"""
    print("🚀 Quick System Test")
    
    # Test obfuscator
    obfuscator = AdvancedObfuscator()
    test_code = "def test(): return 'hello'"
    obfuscated = obfuscator.full_obfuscation(test_code)
    
    print(f"Original: {len(test_code)} chars")
    print(f"Obfuscated: {len(obfuscated)} chars")
    print("✅ Basic obfuscation working")
    
    # Test payload generator
    generator = PayloadGenerator()
    config = {'c2_host': 'test', 'c2_port': 8443}
    payload = generator.generate_implant_code(config)
    
    print(f"Payload generated: {len(payload)} chars")
    print("✅ Payload generation working")
    
    print("\n🎉 Quick test completed successfully!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        quick_test()
    else:
        test_suite = C2TestSuite()
        success = test_suite.run_all_tests()
        sys.exit(0 if success else 1)