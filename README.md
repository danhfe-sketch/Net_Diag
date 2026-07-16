# NetDiag 🌐

A graphical network diagnostic and repair tool for Windows, built with Python. It features a bilingual interface (English/Portuguese) and 15 built-in modules to test, audit, and fix common network issues directly from the desktop.

## Requirements

- **OS:** Windows 10 / 11 (Relies on Windows-specific native commands)
- **Python:** 3.8 or higher

## Dependencies

The only external library required is `customtkinter` for the user interface. You can install it via pip:

```bash
pip install customtkinter
How to Run
Clone this repository or download the project files.

Open your terminal.

Run the main file:

Bash
python NET_Diag.py
⚠️ Important Note: To ensure all repair modules (such as flushing DNS, resetting network adapters, or clearing ARP tables) work correctly, please run your terminal or IDE as Administrator.
