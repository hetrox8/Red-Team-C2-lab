import os
import sys
import time
import random
import platform

class EvasionTechniques:
    def __init__(self):
        self.sandbox_indicators = []
    
    def check_sandbox(self):
        """Basic sandbox detection"""
        checks = [
            self.check_process_list,
            self.check_runtime,
        ]
        
        for check in checks:
            if check():
                return True
        return False
    
    def check_process_list(self):
        """Check for analysis tools"""
        if platform.system() == "Windows":
            try:
                import psutil
                analysis_tools = ['wireshark', 'procmon', 'processhacker']
                for proc in psutil.process_iter(['name']):
                    if any(tool in proc.info['name'].lower() for tool in analysis_tools):
                        return True
            except:
                pass
        return False
    
    def check_runtime(self):
        """Check if system has been running long enough"""
        if platform.system() == "Windows":
            try:
                import psutil
                boot_time = psutil.boot_time()
                uptime = time.time() - boot_time
                return uptime < 300  # Less than 5 minutes
            except:
                pass
        return False
    
    def jittered_sleep(self, base_interval, jitter=0.2):
        """Sleep with random jitter"""
        sleep_time = base_interval * (1 + random.uniform(-jitter, jitter))
        time.sleep(sleep_time)