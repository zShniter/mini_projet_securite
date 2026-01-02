import PyInstaller.__main__
import os
import shutil

def build_malware_exe():
    """Compile the malware simulator to a standalone EXE"""
    
    print("[*] Building malware simulator executable...")
    
    PyInstaller.__main__.run([
        'calculator_malware.py',
        '--onefile',
        '--noconsole',  # Hide console window
        '--icon=calc.ico',  # Calculator icon for disguise
        '--name=AdvancedCalculator.exe',
        '--add-data=malware_engine.py;.',  # Include malware engine
        '--hidden-import=win32com',
        '--hidden-import=win32api',
        '--hidden-import=pythoncom',
        '--clean',
        '--distpath=./dist',
        '--workpath=./build'
    ])
    
    print("[+] Executable built: dist/AdvancedCalculator.exe")
    print("[*] File size:", os.path.getsize("dist/AdvancedCalculator.exe"), "bytes")
    
    # Copy to test locations
    test_dirs = ["test_desktop", "test_documents"]
    for dir_name in test_dirs:
        os.makedirs(dir_name, exist_ok=True)
        shutil.copy2("dist/AdvancedCalculator.exe", 
                    f"{dir_name}/CalculatorTool.exe")
    
    print("[+] Test copies created in test directories")

if __name__ == "__main__":
    build_malware_exe()