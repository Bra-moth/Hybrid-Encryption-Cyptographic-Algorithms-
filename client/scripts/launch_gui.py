"""
GUI Launcher for Hybrid Cryptographic System
Simple launcher script to start the graphical user interface.
"""

import sys
import os

def check_gui_dependencies():
    """
    Check if GUI dependencies are available.
    
    Returns:
        bool: True if GUI can run, False otherwise
    """
    try:
        import tkinter
        return True
    except ImportError:
        print("ERROR: tkinter is not available.")
        print("Please install tkinter to use the graphical interface.")
        print("On Ubuntu/Debian: sudo apt-get install python3-tk")
        print("On CentOS/RHEL: sudo yum install tkinter")
        print("On Windows: tkinter should be included with Python")
        return False

def main():
    """
    Main launcher function.
    """
    print("Hybrid Cryptographic System - GUI Launcher")
    print("=" * 50)
    
    # Check dependencies
    if not check_gui_dependencies():
        sys.exit(1)
    
    # Check if GUI file exists
    if not os.path.exists("crypto_gui.py"):
        print("ERROR: crypto_gui.py not found!")
        print("Please ensure all files are in the same directory.")
        sys.exit(1)
    
    # Check if core modules exist
    required_files = [
        "../../shared/core/hybrid_crypto_system.py",
        "../../shared/core/feistel_cipher.py", 
        "../../shared/core/rsa_encryption.py"
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    if missing_files:
        print(f"ERROR: Missing required files: {', '.join(missing_files)}")
        sys.exit(1)
    
    print("All dependencies found. Starting GUI...")
    
    try:
        # Import and run the GUI
        from crypto_gui import main as gui_main
        gui_main()
    except Exception as e:
        print(f"ERROR: Failed to start GUI: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
