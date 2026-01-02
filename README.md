# Malware Simulation Educational Project

## 📋 Project Overview
**Mini Projet 3: Silent Execution - Simulation d'un malware éducatif**

This educational project simulates modern malware behavior within a controlled environment. The application appears as a legitimate calculator tool while demonstrating key malware techniques for academic analysis purposes.

> ### ⚠️ IMPORTANT DISCLAIMER
> **This project is for EDUCATIONAL PURPOSES ONLY.**
> - All code should be executed in isolated virtual environments.
> - Never deploy on production systems or share with unauthorized users.
> - Intended solely for cybersecurity education and research.
> - Created to understand malware behavior for defensive purposes.

---

## 🎯 Learning Objectives (P3-C1)
- Understand malware persistence mechanisms.
- Analyze self-propagation techniques.
- Study ransomware behavior patterns.
- Learn about stealth and evasion tactics.
- Develop defensive strategies through understanding offensive techniques.

---

## 📁 Project Structure

### Core Files:
- **calculator_malware.py**: Main calculator GUI with hidden malware simulation.
- **malware_engine.py**: Core malware simulation engine implementing various techniques.
- **build_exe.py**: Build script to create standalone executable.
- **restore_system.py**: System restoration tool to undo all simulation changes.

### Supporting Files:
- **Project Specifications**: Mini projet - 2025_2026.pdf.
- **calc.ico**: Calculator icon for disguise.

---

## 🔧 Features Simulated

### 1. Legitimate Frontend
- Fully functional calculator with modern GUI.
- Standard calculator operations (+, -, ×, ÷, %, etc.).
- Memory functions (MC, MR, M+, M-, MS).

### 2. Hidden Malware Simulation
#### Persistence Mechanisms:
- Startup folder installation.
- Registry run key modification.
- Scheduled task creation.

#### Self-Propagation:
- Copy to multiple user directories.
- Disguise with legitimate names.
- Shortcut creation.

#### File Analysis:
- File enumeration and cataloging.
- Hash calculation for fingerprinting.
- Target valuable file types (.docx, .pdf, .xlsx).

#### Ransomware Simulation:
- File "encryption" simulation (renaming).
- Ransom note creation.
- Decryption tool generation.

#### Stealth Techniques:
- Hidden directories and files.
- Log cleanup routines.
- Background execution.

---

## 🚀 Installation & Usage

### Prerequisites
- Python 3.8+
- Required packages:
```bash
pip install pyinstaller pypiwin32 psutil

```
### Building the Executable
code
```Bash
python build_exe.py

```

This creates dist/AdvancedCalculator.exe with test copies in test_desktop/ and test_documents/.

### Running the Simulation
1) Execute the built calculator.
2) Use calculator normally (triggers hidden behaviors).
3) Memory buttons activate specific malware simulations:
- MC: Cleanup logs
- MR: Enumerate files
- M+: Propagate self
- M-: Implement stealth
- MS: Simulate ransomware
### System Restoration
To undo all changes:

``` Bash
python restore_system.py
```
Type YES when prompted to confirm restoration.


### 🆘 Support
For questions about educational use or technical issues:
1) Review the restoration tool first.
2) Check simulation logs in ``` %APPDATA%\WindowsUpdate\. ```
3) Use virtual machine snapshots for easy recovery.