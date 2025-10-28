"""
GUI Launcher - Run from Anywhere
Simple script to launch the GUI from any directory.
"""

import os
import sys
from pathlib import Path


def find_project_root():
    """
    Find the project root directory.
    """
    current_dir = Path(__file__).parent.resolve()
    
    # Look for the main_launcher.py file
    while current_dir != current_dir.parent:
        if (current_dir / "main_launcher.py").exists():
            return current_dir
        current_dir = current_dir.parent
    
    # If not found, assume current directory is project root
    return Path.cwd()


def main():
    """
    Main launcher function.
    """
    print("Hybrid Cryptographic System - GUI Launcher")
    print("=" * 50)
    
    # Find project root
    project_root = find_project_root()
    print(f"Project root: {project_root}")
    
    # Change to project root
    os.chdir(project_root)
    
    # Launch GUI
    try:
        print("Launching GUI...")
        os.system("python client/scripts/launch_gui.py")
    except Exception as e:
        print(f"Error launching GUI: {str(e)}")


if __name__ == "__main__":
    main()
