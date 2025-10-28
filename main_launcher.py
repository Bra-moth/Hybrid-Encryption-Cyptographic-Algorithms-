"""
Hybrid Cryptographic System - Main Project Launcher
Unified launcher for the restructured hybrid cryptographic system.

Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"
"""

import os
import sys
from pathlib import Path


def display_project_structure():
    """
    Display the current project structure.
    """
    print("Hybrid Cryptographic System - Project Structure")
    print("=" * 60)
    print()
    
    structure = """
    GW/
    ├── client/                          # Client-side components
    │   ├── keys/                        # Client cryptographic keys
    │   ├── encrypted/                   # Client encrypted messages
    │   ├── scripts/                    # Client scripts and tools
    │   │   ├── crypto_gui.py           # Graphical user interface
    │   │   └── launch_gui.py           # GUI launcher
    │   └── client_main.py              # Client main component
    │
    ├── server/                          # Server-side components
    │   ├── keys/                        # Server cryptographic keys
    │   ├── encrypted/                   # Server encrypted messages
    │   ├── scripts/                    # Server scripts and tools
    │   └── server_main.py              # Server main component
    │
    ├── shared/                          # Shared components
    │   ├── core/                        # Core cryptographic modules
    │   │   ├── feistel_cipher.py       # Feistel cipher implementation
    │   │   ├── rsa_encryption.py       # RSA encryption implementation
    │   │   └── hybrid_crypto_system.py # Main hybrid system
    │   ├── utils/                       # Utility tools
    │   │   ├── launcher.py             # System launcher
    │   │   └── client_server_demo.py   # Communication demo
    │   └── tests/                       # Test modules
    │
    ├── docs/                            # Documentation
    │   ├── hybrid_crypto_paper.pdf     # Research paper
    │   ├── hybrid_crypto_paper.tex     # LaTeX source
    │   └── NCOS-NDSC*.pdf              # Assignment documents
    │
    └── requirements.txt                 # Python dependencies
    """
    
    print(structure)


def check_project_structure():
    """
    Check if the project structure is properly organized.
    """
    print("Checking Project Structure...")
    print("-" * 30)
    
    required_dirs = [
        "client/keys", "client/encrypted", "client/scripts",
        "server/keys", "server/encrypted", "server/scripts",
        "shared/core", "shared/utils", "shared/tests",
        "docs"
    ]
    
    required_files = [
        "client/client_main.py",
        "server/server_main.py",
        "shared/core/feistel_cipher.py",
        "shared/core/rsa_encryption.py",
        "shared/core/hybrid_crypto_system.py",
        "client/scripts/crypto_gui.py",
        "shared/utils/launcher.py",
        "shared/utils/client_server_demo.py",
        "requirements.txt"
    ]
    
    missing_dirs = []
    missing_files = []
    
    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            missing_dirs.append(dir_path)
        else:
            print(f"✓ {dir_path}")
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
        else:
            print(f"✓ {file_path}")
    
    if missing_dirs:
        print(f"\n❌ Missing directories: {', '.join(missing_dirs)}")
    
    if missing_files:
        print(f"\n❌ Missing files: {', '.join(missing_files)}")
    
    if not missing_dirs and not missing_files:
        print("\n✅ Project structure is properly organized!")
        return True
    else:
        print("\n❌ Project structure needs attention.")
        return False


def display_menu():
    """
    Display the main menu.
    """
    print("\nMain Menu:")
    print("1. Display Project Structure")
    print("2. Check Project Organization")
    print("3. Run Client Component")
    print("4. Run Server Component")
    print("5. Run Client-Server Communication Demo")
    print("6. Launch GUI (Client)")
    print("7. Run Core System Tests")
    print("8. View Documentation")
    print("0. Exit")
    print("-" * 40)


def run_client():
    """
    Run the client component.
    """
    print("\nStarting Client Component...")
    try:
        os.system("python client/client_main.py")
    except Exception as e:
        print(f"Error running client: {str(e)}")


def run_server():
    """
    Run the server component.
    """
    print("\nStarting Server Component...")
    try:
        os.system("python server/server_main.py")
    except Exception as e:
        print(f"Error running server: {str(e)}")


def run_demo():
    """
    Run the client-server communication demo.
    """
    print("\nStarting Client-Server Communication Demo...")
    try:
        os.system("python shared/utils/client_server_demo.py")
    except Exception as e:
        print(f"Error running demo: {str(e)}")


def launch_gui():
    """
    Launch the GUI.
    """
    print("\nLaunching GUI...")
    try:
        # Change to client/scripts directory and run GUI
        os.chdir("client/scripts")
        os.system("python launch_gui.py")
        os.chdir("../..")  # Return to project root
    except Exception as e:
        print(f"Error launching GUI: {str(e)}")


def run_tests():
    """
    Run core system tests.
    """
    print("\nRunning Core System Tests...")
    try:
        # Add shared core to path
        sys.path.append("shared/core")
        
        print("Testing Feistel Cipher...")
        os.system("python shared/core/feistel_cipher.py")
        
        print("\nTesting RSA Encryption...")
        os.system("python shared/core/rsa_encryption.py")
        
        print("\nTesting Hybrid System...")
        os.system("python shared/core/hybrid_crypto_system.py")
        
    except Exception as e:
        print(f"Error running tests: {str(e)}")


def view_docs():
    """
    View documentation.
    """
    print("\nAvailable Documentation:")
    print("-" * 30)
    
    docs_dir = Path("docs")
    if docs_dir.exists():
        for doc_file in docs_dir.glob("*.pdf"):
            print(f"📄 {doc_file.name}")
        for doc_file in docs_dir.glob("*.tex"):
            print(f"📝 {doc_file.name}")
    else:
        print("No documentation directory found.")
    
    print("\nTo view PDF files, open them with your preferred PDF viewer.")
    print("To view LaTeX source, open with a text editor or LaTeX compiler.")


def main():
    """
    Main launcher function.
    """
    print("Hybrid Cryptographic System - Main Project Launcher")
    print("=" * 60)
    print("Based on: 'Implementation and Evaluation of a Hybrid Cryptographic Model")
    print("          Integrating Feistel Cipher and RSA Encryption'")
    print("=" * 60)
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (0-8): ").strip()
            
            if choice == '0':
                print("\nGoodbye!")
                break
            elif choice == '1':
                display_project_structure()
            elif choice == '2':
                check_project_structure()
            elif choice == '3':
                run_client()
            elif choice == '4':
                run_server()
            elif choice == '5':
                run_demo()
            elif choice == '6':
                launch_gui()
            elif choice == '7':
                run_tests()
            elif choice == '8':
                view_docs()
            else:
                print("Invalid choice. Please enter 0-8.")
            
            if choice != '0':
                input("\nPress Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {str(e)}")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
