NetDiag 🌐
NetDiag is an advanced network diagnostic and automated repair tool built with Python and CustomTkinter. It provides network administrators, IT technicians, and power users with a modern, dark-themed GUI to troubleshoot, audit, and fix common (and complex) Windows network issues directly from the desktop.

✨ Features
15 Advanced Modules: Comprehensive toolkit covering everything from simple TCP/IP loopback tests to physical hardware adapter resets and routing table flushes.

Real-Time Bilingual UI: Seamlessly switch between English and Portuguese on the fly without needing to restart the application.

Live Console: Integrated terminal that displays real-time execution logs, pings, and system feedback.

Master Telemetry Report: One-click generation of a comprehensive network dump (IPConfig, Routes, Netstat) saved directly to your Desktop.

Modern Interface: Built with customtkinter for a sleek, responsive, and dark-themed user experience.

🧰 Diagnostic & Repair Modules
TCP/IP and Loopback Audit: Verifies OS logical network card integrity.

DNS Resolution Diagnosis: Tests domain conversions and flushes DNS/NetBIOS cache.

Gateway (Router) Analysis: Discovers local router IP and tests physical connection viability.

ARP Table Cleanup: Inspects local network cache and destroys the ARP table to resolve IP conflicts.

Malicious Proxy Removal: Checks for traffic hijackers and forces proxy deletion via CMD and Registry.

Physical Hardware Reset: Forcibly disables and re-enables Wi-Fi/Ethernet adapters to bypass driver lockups.

Wi-Fi Profiles Cleanup: Lists saved networks and allows forced deletion of all credentials.

Firewall Restoration: Resets Windows Defender Firewall to Microsoft's secure defaults.

Public DNS Injection: Injects Google's global DNS (8.8.8.8 / 8.8.4.4) directly into the Wi-Fi interface.

HOSTS File Audit: Scans for malware redirects and restores the Windows HOSTS file to its original state.

Clock Synchronization (NTP): Fixes HTTPS/SSL blocks by forcing global time server synchronization.

OSPF/Static Routing Table: Inspects routes and executes a Route Flush to clear persistent bad routes.

Policy Update (GPUpdate): Forces local and Active Directory Group Policy re-evaluation.

Active Port Analysis (Netstat): Logs open TCP/UDP ports and active established connections.

Stress Test & Packet Loss: Calculates Jitter and packet loss to identify physical ISP defects.

⚙️ Prerequisites
Operating System: Windows 10 / 11 (Due to the use of Windows-specific network commands like netsh, ipconfig, w32tm).

Python: Version 3.8 or higher.

Required Libraries
The project relies on customtkinter for the graphical interface. Install it via pip:

Bash
pip install customtkinter
🚀 Installation & Usage
Clone the repository:

Bash
git clone https://github.com/yourusername/NetDiag.git
cd NetDiag
Run the application:
For the best experience and to ensure all repair scripts execute correctly, it is highly recommended to run the terminal or IDE as an Administrator.

Bash
python NET_Diag.py
Switch Language:
Use the dropdown menu at the bottom left of the sidebar to switch between Portuguese and English instantly.

⚠️ Disclaimer
This tool executes system-level commands (e.g., flushing DNS, resetting network adapters, modifying the registry, editing the HOSTS file). You must run this application with Administrator privileges for the repair modules to function correctly. Use the repair tools responsibly, as some actions (like Route Flushes) will temporarily drop your active network connections.
