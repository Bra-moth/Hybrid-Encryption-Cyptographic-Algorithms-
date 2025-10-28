"""
Hybrid Cryptographic System Launcher
Simple launcher for the hybrid cryptographic system implementation.

Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"
"""

import os
import sys
import subprocess
import importlib.util


def check_dependencies():
    """
    Check if all required dependencies are installed.
    
    Returns:
        bool: True if all dependencies are available
    """
    required_modules = [
        'cryptography',
        'hashlib',
        'json',
        'base64',
        'time',
        'os'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            if module == 'cryptography':
                import cryptography
                # Check for specific cryptography components
                from cryptography.hazmat.primitives.asymmetric import rsa
                from cryptography.hazmat.primitives import hashes, serialization
                from cryptography.hazmat.backends import default_backend
            else:
                importlib.import_module(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print(f"[ERROR] Missing required modules: {', '.join(missing_modules)}")
        print("Please install missing dependencies:")
        print("  pip install cryptography")
        return False
    
    return True


def display_banner():
    """
    Display the launcher banner.
    """
    print("=" * 80)
    print("                    Hybrid Cryptographic System Launcher")
    print("")
    print("Based on: 'Implementation and Evaluation of a Hybrid Cryptographic Model")
    print("          Integrating Feistel Cipher and RSA Encryption'")
    print("")
    print("Features:")
    print("  * Feistel Cipher (256-bit keys, 16 rounds, SHA-256 round function)")
    print("  * RSA-2048 (OAEP padding, PSS signatures)")
    print("  * Perfect Forward Secrecy")
    print("  * Digital Signatures & Message Integrity")
    print("  * Hybrid Encryption Architecture")
    print("=" * 80)


def display_menu():
    """
    Display the launcher menu.
    """
    print("\nLauncher Menu:")
    print("1. Run Interactive Demo")
    print("2. Test Feistel Cipher")
    print("3. Test RSA Encryption")
    print("4. Test Hybrid System")
    print("5. Run All Tests")
    print("6. Check Dependencies")
    print("7. Show System Information")
    print("0. Exit")
    print("-" * 40)


def run_interactive_demo():
    """
    Run the interactive crypto demo.
    """
    print("\nStarting Interactive Demo...")
    try:
        from crypto_demo import main
        main()
    except ImportError as e:
        print(f"[ERROR] Failed to import crypto demo: {str(e)}")
    except Exception as e:
        print(f"[ERROR] Demo execution failed: {str(e)}")


def test_feistel_cipher():
    """
    Test the Feistel cipher implementation.
    """
    print("\nTesting Feistel Cipher...")
    try:
        from feistel_cipher import test_feistel_cipher
        test_feistel_cipher()
    except ImportError as e:
        print(f"[ERROR] Failed to import Feistel cipher: {str(e)}")
    except Exception as e:
        print(f"[ERROR] Feistel cipher test failed: {str(e)}")


def test_rsa_encryption():
    """
    Test the RSA encryption implementation.
    """
    print("\nTesting RSA Encryption...")
    try:
        from rsa_encryption import test_rsa_encryption
        test_rsa_encryption()
    except ImportError as e:
        print(f"[ERROR] Failed to import RSA encryption: {str(e)}")
    except Exception as e:
        print(f"[ERROR] RSA encryption test failed: {str(e)}")


def test_hybrid_system():
    """
    Test the hybrid cryptographic system.
    """
    print("\nTesting Hybrid System...")
    try:
        from hybrid_crypto_system import test_hybrid_crypto_system
        test_hybrid_crypto_system()
    except ImportError as e:
        print(f"[ERROR] Failed to import hybrid system: {str(e)}")
    except Exception as e:
        print(f"[ERROR] Hybrid system test failed: {str(e)}")


def run_all_tests():
    """
    Run all tests.
    """
    print("\nRunning All Tests...")
    print("=" * 50)
    
    test_feistel_cipher()
    print("\n" + "=" * 50)
    
    test_rsa_encryption()
    print("\n" + "=" * 50)
    
    test_hybrid_system()
    print("\n" + "=" * 50)
    
    print("\n[OK] All tests completed!")


def check_dependencies_detailed():
    """
    Check and display detailed dependency information.
    """
    print("\nChecking Dependencies...")
    print("-" * 25)
    
    # Check Python version
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 7):
        print("[WARNING] Python 3.7+ recommended")
    else:
        print("[OK] Python version is compatible")
    
    # Check required modules
    modules_to_check = [
        ('cryptography', 'Cryptographic operations'),
        ('hashlib', 'Hash functions'),
        ('json', 'JSON handling'),
        ('base64', 'Base64 encoding'),
        ('time', 'Time operations'),
        ('os', 'Operating system interface')
    ]
    
    for module_name, description in modules_to_check:
        try:
            if module_name == 'cryptography':
                import cryptography
                version = cryptography.__version__
                print(f"[OK] {module_name} v{version} - {description}")
            else:
                importlib.import_module(module_name)
                print(f"[OK] {module_name} - {description}")
        except ImportError:
            print(f"[ERROR] {module_name} - {description} (MISSING)")
    
    # Check file structure
    print("\nChecking File Structure...")
    required_files = [
        'feistel_cipher.py',
        'rsa_encryption.py',
        'hybrid_crypto_system.py',
        'crypto_demo.py',
        'requirements.txt',
        'README.md'
    ]
    
    for filename in required_files:
        if os.path.exists(filename):
            print(f"[OK] {filename}")
        else:
            print(f"[ERROR] {filename} (MISSING)")


def show_system_info():
    """
    Show system information.
    """
    print("\nSystem Information")
    print("-" * 20)
    
    try:
        from hybrid_crypto_system import HybridCryptoSystem
        hybrid = HybridCryptoSystem()
        info = hybrid.get_system_info()
        
        print("Hybrid Cryptographic System:")
        print(f"  Feistel Cipher:")
        print(f"    - Key size: {info['feistel_cipher']['key_size']} bytes (256 bits)")
        print(f"    - Rounds: {info['feistel_cipher']['rounds']}")
        print(f"    - Block size: {info['feistel_cipher']['block_size']} bytes (128 bits)")
        print(f"  RSA Encryption:")
        print(f"    - Key size: {info['rsa_encryption']['key_size']} bits")
        print(f"  Features:")
        for feature in info['features']:
            print(f"    - {feature}")
        
        print(f"\nMathematical Framework:")
        print(f"  E(F,RSA)(P) = {{E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}}")
        print(f"  Where:")
        print(f"    - P = Plaintext message")
        print(f"    - K = Random 256-bit Feistel key")
        print(f"    - F(K, P) = Feistel cipher encryption")
        print(f"    - E_RSA(K, PK_rec) = RSA encryption of Feistel key")
        print(f"    - S_RSA(H(P), SK_sen) = RSA signature of message hash")
        
    except Exception as e:
        print(f"[ERROR] Failed to get system information: {str(e)}")


def main():
    """
    Main launcher function.
    """
    display_banner()
    
    # Check dependencies first
    if not check_dependencies():
        print("\nPlease install missing dependencies and try again.")
        return
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (0-7): ").strip()
            
            if choice == '0':
                print("\nGoodbye!")
                break
            elif choice == '1':
                run_interactive_demo()
            elif choice == '2':
                test_feistel_cipher()
            elif choice == '3':
                test_rsa_encryption()
            elif choice == '4':
                test_hybrid_system()
            elif choice == '5':
                run_all_tests()
            elif choice == '6':
                check_dependencies_detailed()
            elif choice == '7':
                show_system_info()
            else:
                print("[ERROR] Invalid choice. Please enter 0-7.")
            
            if choice != '0':
                input("\nPress Enter to continue...")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"[ERROR] Unexpected error: {str(e)}")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
