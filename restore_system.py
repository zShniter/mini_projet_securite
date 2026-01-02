"""
EDUCATIONAL RESTORATION TOOL
Run this to undo all changes made by the malware simulation
"""
import os
import json
import shutil
import winreg
import subprocess
from pathlib import Path

class SystemRestorer:
    def __init__(self):
        self.user_profile = os.path.expanduser("~")
        self.appdata = os.getenv('APPDATA')
        self.malware_dir = os.path.join(self.appdata, "WindowsUpdate")
    
    def remove_persistence(self):
        """Remove all persistence mechanisms"""
        
        # 1. Remove from Startup folder
        startup_path = os.path.join(self.appdata, "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
        startup_files = ["WindowsUpdateHelper.exe", "Calculator.exe", "SystemHelper.exe"]
        
        for file in startup_files:
            try:
                os.remove(os.path.join(startup_path, file))
                print(f"[-] Removed from Startup: {file}")
            except:
                pass
        
        # 2. Remove Registry entries
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                                "Software\\Microsoft\\Windows\\CurrentVersion\\Run", 
                                0, winreg.KEY_ALL_ACCESS)
            
            values_to_remove = ["WindowsUpdateService", "CalculatorTool", "SystemHelper"]
            for value in values_to_remove:
                try:
                    winreg.DeleteValue(key, value)
                    print(f"[-] Removed Registry value: {value}")
                except:
                    pass
            
            winreg.CloseKey(key)
        except Exception as e:
            print(f"[!] Registry cleanup failed: {e}")
        
        # 3. Remove scheduled tasks
        tasks = ["WindowsUpdateMaintenance", "SystemOptimizer", "CalculatorUpdate"]
        for task in tasks:
            try:
                subprocess.run(f'schtasks /delete /tn "{task}" /f', 
                             shell=True, capture_output=True)
                print(f"[-] Removed scheduled task: {task}")
            except:
                pass
    
    def remove_propagated_copies(self):
        """Remove all copies of the malware"""
        
        target_locations = [
            os.path.join(self.user_profile, "Desktop"),
            os.path.join(self.user_profile, "Documents"),
            os.path.join(self.user_profile, "Downloads"),
            os.path.join(self.user_profile, "Videos"),
            os.path.join(self.user_profile, "Pictures"),
            os.path.join(os.getenv('PUBLIC'), "Desktop")
        ]
        
        malware_names = [
            "AdvancedCalculator.exe",
            "Calculator.exe",
            "SystemHelper.exe",
            "WindowsUpdate.exe",
            "AdobeUpdater.exe",
            "JavaUpdater.exe",
            "Quick Calculator.lnk"
        ]
        
        for location in target_locations:
            if os.path.exists(location):
                for name in malware_names:
                    target = os.path.join(location, name)
                    if os.path.exists(target):
                        try:
                            os.remove(target)
                            print(f"[-] Removed malware copy: {target}")
                        except:
                            pass
        
        # Remove shortcuts
        for location in target_locations:
            shortcut = os.path.join(location, "Quick Calculator.lnk")
            url_shortcut = os.path.join(location, "Quick Calculator.url")
            
            for shortcut_file in [shortcut, url_shortcut]:
                if os.path.exists(shortcut_file):
                    try:
                        os.remove(shortcut_file)
                    except:
                        pass
    
    def restore_encrypted_files(self):
        """Restore files from ransomware simulation"""
        
        encryption_log = os.path.join(self.malware_dir, "encryption_log.json")
        
        if os.path.exists(encryption_log):
            with open(encryption_log, "r") as f:
                files = json.load(f)
            
            restored = 0
            for file_info in files:
                try:
                    original = file_info["original"]
                    encrypted_copy = file_info["encrypted_copy"]
                    
                    # Remove .LOCKED extension
                    if os.path.exists(original + ".LOCKED"):
                        os.rename(original + ".LOCKED", original)
                    
                    # Remove encrypted copy
                    if os.path.exists(encrypted_copy):
                        os.remove(encrypted_copy)
                    
                    restored += 1
                    
                except Exception as e:
                    print(f"[!] Failed to restore {file_info.get('original', 'unknown')}: {e}")
            
            print(f"[+] Restored {restored} files")
    
    def clean_malware_artifacts(self):
        """Remove all malware logs and data"""
        
        if os.path.exists(self.malware_dir):
            try:
                shutil.rmtree(self.malware_dir)
                print(f"[-] Removed malware directory: {self.malware_dir}")
            except Exception as e:
                print(f"[!] Failed to remove malware directory: {e}")
        
        # Remove ransom note
        ransom_note = os.path.join(self.user_profile, "Desktop", "!!!READ_ME!!!.txt")
        if os.path.exists(ransom_note):
            os.remove(ransom_note)
            print(f"[-] Removed ransom note")
        
        # Remove decryptor
        decryptor = os.path.join(self.user_profile, "Desktop", "FileRestoreTool.py")
        if os.path.exists(decryptor):
            os.remove(decryptor)
    
    def restore_system(self):
        """Main restoration function"""
        
        print("=" * 60)
        print("EDUCATIONAL MALWARE SIMULATION - SYSTEM RESTORATION")
        print("=" * 60)
        print("\nThis will undo all changes made by the malware simulation.")
        print("WARNING: This is for EDUCATIONAL PURPOSES only.\n")
        
        confirm = input("Type 'YES' to continue: ")
        if confirm != "YES":
            print("[!] Restoration cancelled.")
            return
        
        print("\n[*] Starting system restoration...")
        
        self.remove_persistence()
        self.remove_propagated_copies()
        self.restore_encrypted_files()
        self.clean_malware_artifacts()
        
        print("\n" + "=" * 60)
        print("[+] SYSTEM RESTORATION COMPLETED")
        print("[+] All simulated malware artifacts have been removed.")
        print("[+] Educational simulation completed successfully.")
        print("=" * 60)

if __name__ == "__main__":
    restorer = SystemRestorer()
    restorer.restore_system()