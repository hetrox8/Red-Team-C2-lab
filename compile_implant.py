#!/usr/bin/env python3
"""
Automated implant compilation
"""

import os
import subprocess
import time

def compile_implant():
    print("Ì¥ß Compiling Red Team Implant...")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--noconsole', 
        '--name', 'SystemService',
        'test_implant.py'
    ]
    
    try:
        # Run compilation
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("‚úÖ Compilation successful!")
            
            # Check output
            if os.path.exists('dist/SystemService.exe'):
                file_size = os.path.getsize('dist/SystemService.exe')
                print(f"Ì≥Å Output: dist/SystemService.exe ({file_size} bytes)")
                
                # Test if it runs
                print("Ì∑™ Testing executable...")
                test_process = subprocess.Popen(['dist/SystemService.exe'], 
                                              stdout=subprocess.PIPE, 
                                              stderr=subprocess.PIPE)
                time.sleep(3)
                test_process.terminate()
                print("‚úÖ Executable test completed")
                
            return True
        else:
            print(f"‚ùå Compilation failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"‚ùå Error: {e}")
        return False

if __name__ == "__main__":
    compile_implant()
