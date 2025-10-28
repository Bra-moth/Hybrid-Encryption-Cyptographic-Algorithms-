"""
Decryption Diagnostic Tool
Helps diagnose and fix decryption issues in the hybrid cryptographic system.
"""

import os
import json
from hybrid_crypto_system import HybridCryptoSystem


def check_key_files():
    """
    Check what key files are available.
    
    Returns:
        dict: Information about available key files
    """
    key_files = {
        'sender_private': 'sender_private.pem',
        'sender_public': 'sender_public.pem',
        'recipient_private': 'recipient_private.pem',
        'recipient_public': 'recipient_public.pem'
    }
    
    available_keys = {}
    for key_name, filename in key_files.items():
        available_keys[key_name] = os.path.exists(filename)
    
    return available_keys


def check_encrypted_files():
    """
    Check what encrypted message files are available.
    
    Returns:
        list: List of encrypted message files
    """
    encrypted_files = []
    for filename in os.listdir('.'):
        if filename.startswith('encrypted_message_') and filename.endswith('.json'):
            encrypted_files.append(filename)
    
    return encrypted_files


def diagnose_decryption_issue():
    """
    Diagnose common decryption issues.
    """
    print("Hybrid Cryptographic System - Decryption Diagnostic")
    print("=" * 60)
    
    # Check key files
    print("\n1. Checking Key Files:")
    print("-" * 25)
    available_keys = check_key_files()
    
    for key_name, exists in available_keys.items():
        status = "[OK]" if exists else "[MISSING]"
        print(f"  {status} {key_name}: {'Available' if exists else 'Missing'}")
    
    # Check encrypted files
    print("\n2. Checking Encrypted Files:")
    print("-" * 30)
    encrypted_files = check_encrypted_files()
    
    if encrypted_files:
        print(f"  Found {len(encrypted_files)} encrypted message file(s):")
        for filename in encrypted_files:
            print(f"    - {filename}")
    else:
        print("  No encrypted message files found")
    
    # Diagnose issues
    print("\n3. Diagnosis:")
    print("-" * 15)
    
    all_keys_available = all(available_keys.values())
    
    if not all_keys_available:
        print("  [ERROR] ISSUE: Missing key files")
        print("  SOLUTION: Generate new keys using the GUI or command line")
        print("  COMMAND: python -c \"from hybrid_crypto_system import HybridCryptoSystem; h = HybridCryptoSystem(); h.create_key_pair('sender_private.pem', 'sender_public.pem'); h.create_key_pair('recipient_private.pem', 'recipient_public.pem')\"")
        return False
    
    if not encrypted_files:
        print("  [ERROR] ISSUE: No encrypted files to decrypt")
        print("  SOLUTION: Encrypt a message first using the GUI or command line")
        return False
    
    # Test decryption with first encrypted file
    print("\n4. Testing Decryption:")
    print("-" * 25)
    
    try:
        hybrid = HybridCryptoSystem()
        sender_private, sender_public = hybrid.load_key_pair('sender_private.pem', 'sender_public.pem')
        recipient_private, recipient_public = hybrid.load_key_pair('recipient_private.pem', 'recipient_public.pem')
        
        print("  [OK] Keys loaded successfully")
        
        # Test with first encrypted file
        test_file = encrypted_files[0]
        print(f"  Testing decryption with: {test_file}")
        
        with open(test_file, 'r') as f:
            encrypted_package = json.load(f)
        
        decrypted_message, signature_valid = hybrid.decrypt_message(
            encrypted_package, recipient_private, sender_public
        )
        
        print(f"  [OK] Decryption successful!")
        print(f"  [OK] Signature valid: {signature_valid}")
        print(f"  [OK] Decrypted message: {decrypted_message[:50]}{'...' if len(decrypted_message) > 50 else ''}")
        
        return True
        
    except Exception as e:
        print(f"  [ERROR] Decryption failed: {str(e)}")
        
        if "No such file or directory" in str(e):
            print("  CAUSE: Key files not found")
            print("  SOLUTION: Generate new keys")
        elif "RSA decryption failed" in str(e):
            print("  CAUSE: Encrypted message was created with different keys")
            print("  SOLUTION: Use the correct keys or create a new encrypted message")
        elif "JSON" in str(e):
            print("  CAUSE: Invalid encrypted file format")
            print("  SOLUTION: Use a valid encrypted message file")
        else:
            print("  CAUSE: Unknown error")
            print("  SOLUTION: Check the error message and try again")
        
        return False


def fix_decryption_issue():
    """
    Attempt to fix common decryption issues.
    """
    print("\n5. Attempting to Fix Issues:")
    print("-" * 35)
    
    available_keys = check_key_files()
    
    # Generate missing keys
    if not all(available_keys.values()):
        print("  Generating missing keys...")
        try:
            hybrid = HybridCryptoSystem()
            
            if not available_keys['sender_private'] or not available_keys['sender_public']:
                hybrid.create_key_pair('sender_private.pem', 'sender_public.pem')
                print("    [OK] Sender keys generated")
            
            if not available_keys['recipient_private'] or not available_keys['recipient_public']:
                hybrid.create_key_pair('recipient_private.pem', 'recipient_public.pem')
                print("    [OK] Recipient keys generated")
            
            print("  [OK] All keys generated successfully!")
            return True
            
        except Exception as e:
            print(f"  [ERROR] Failed to generate keys: {str(e)}")
            return False
    
    return True


def create_test_message():
    """
    Create a test encrypted message for verification.
    """
    print("\n6. Creating Test Message:")
    print("-" * 30)
    
    try:
        hybrid = HybridCryptoSystem()
        sender_private, sender_public = hybrid.load_key_pair('sender_private.pem', 'sender_public.pem')
        recipient_private, recipient_public = hybrid.load_key_pair('recipient_private.pem', 'recipient_public.pem')
        
        test_message = "This is a test message to verify encryption/decryption is working correctly."
        encrypted_package = hybrid.encrypt_message(test_message, recipient_public, sender_private)
        
        # Save test message
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"test_message_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(encrypted_package, f, indent=2)
        
        print(f"  [OK] Test message created: {filename}")
        
        # Test decryption
        decrypted_message, signature_valid = hybrid.decrypt_message(
            encrypted_package, recipient_private, sender_public
        )
        
        print(f"  [OK] Test decryption successful: {signature_valid}")
        print(f"  [OK] Message matches: {test_message == decrypted_message}")
        
        return True
        
    except Exception as e:
        print(f"  [ERROR] Failed to create test message: {str(e)}")
        return False


def main():
    """
    Main diagnostic function.
    """
    success = diagnose_decryption_issue()
    
    if not success:
        print("\n" + "=" * 60)
        print("ATTEMPTING TO FIX ISSUES...")
        print("=" * 60)
        
        if fix_decryption_issue():
            print("\n" + "=" * 60)
            print("RE-TESTING AFTER FIXES...")
            print("=" * 60)
            
            if diagnose_decryption_issue():
                print("\n" + "=" * 60)
                print("CREATING TEST MESSAGE...")
                print("=" * 60)
                create_test_message()
                
                print("\n[SUCCESS] DECRYPTION ISSUES RESOLVED!")
                print("The system is now working correctly.")
            else:
                print("\n[ERROR] Issues could not be resolved automatically.")
                print("Please check the error messages above and try manual fixes.")
        else:
            print("\n[ERROR] Could not fix the issues automatically.")
            print("Please generate keys manually and try again.")
    else:
        print("\n[SUCCESS] NO ISSUES FOUND!")
        print("The decryption system is working correctly.")
        
        # Create a test message anyway for verification
        create_test_message()


if __name__ == "__main__":
    main()
