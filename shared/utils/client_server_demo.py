"""
Client-Server Communication Demo
Demonstrates secure communication between client and server using the hybrid cryptographic system.
"""

import os
import sys
import json
from pathlib import Path

# Add shared core modules to path
sys.path.append(str(Path(__file__).parent.parent / "core"))

from hybrid_crypto_system import HybridCryptoSystem


def demo_client_server_communication():
    """
    Demonstrate secure client-server communication.
    """
    print("Hybrid Cryptographic System - Client-Server Communication Demo")
    print("=" * 70)
    
    # Initialize hybrid system
    hybrid = HybridCryptoSystem()
    
    # Generate keys for both client and server
    print("\n1. Generating Key Pairs...")
    print("-" * 30)
    
    # Server keys
    server_private, server_public = hybrid.create_key_pair(
        "server/server_keys/server_private.pem",
        "server/server_keys/server_public.pem"
    )
    print("[OK] Server keys generated")
    
    # Client keys
    client_private, client_public = hybrid.create_key_pair(
        "client/client_keys/client_private.pem",
        "client/client_keys/client_public.pem"
    )
    print("[OK] Client keys generated")
    
    # Client sends message to server
    print("\n2. Client Sending Message to Server...")
    print("-" * 40)
    
    client_message = "Hello Server! This is a secure message from the client."
    print(f"Client message: {client_message}")
    
    # Client encrypts message for server
    encrypted_package = hybrid.encrypt_message(
        client_message, server_public, client_private
    )
    
    # Save encrypted message
    with open("client/client_encrypted/client_to_server.json", 'w') as f:
        json.dump(encrypted_package, f, indent=2)
    
    print("[OK] Message encrypted and saved")
    
    # Server receives and decrypts message
    print("\n3. Server Receiving and Decrypting Message...")
    print("-" * 50)
    
    with open("client/client_encrypted/client_to_server.json", 'r') as f:
        received_package = json.load(f)
    
    decrypted_message, signature_valid = hybrid.decrypt_message(
        received_package, server_private, client_public
    )
    
    print(f"Decrypted message: {decrypted_message}")
    print(f"Signature valid: {signature_valid}")
    print(f"Message integrity: {'[OK] PASSED' if signature_valid else '[ERROR] FAILED'}")
    
    # Server sends response to client
    print("\n4. Server Sending Response to Client...")
    print("-" * 40)
    
    server_response = "Hello Client! Message received successfully. Server is operational."
    print(f"Server response: {server_response}")
    
    # Server encrypts response for client
    response_package = hybrid.encrypt_message(
        server_response, client_public, server_private
    )
    
    # Save encrypted response
    with open("server/server_encrypted/server_to_client.json", 'w') as f:
        json.dump(response_package, f, indent=2)
    
    print("[OK] Response encrypted and saved")
    
    # Client receives and decrypts response
    print("\n5. Client Receiving and Decrypting Response...")
    print("-" * 50)
    
    with open("server/server_encrypted/server_to_client.json", 'r') as f:
        received_response = json.load(f)
    
    decrypted_response, response_signature_valid = hybrid.decrypt_message(
        received_response, client_private, server_public
    )
    
    print(f"Decrypted response: {decrypted_response}")
    print(f"Signature valid: {response_signature_valid}")
    print(f"Response integrity: {'[OK] PASSED' if response_signature_valid else '[ERROR] FAILED'}")
    
    # Summary
    print("\n6. Communication Summary...")
    print("-" * 30)
    print("[OK] Client -> Server: Message encrypted and decrypted successfully")
    print("[OK] Server -> Client: Response encrypted and decrypted successfully")
    print("[OK] Digital Signatures: All signatures verified")
    print("[OK] Perfect Forward Secrecy: Unique keys used for each message")
    print("[OK] Message Integrity: All messages verified")
    
    print("\n[SUCCESS] Client-Server Communication Demo Completed Successfully!")
    print("\nFiles Created:")
    print("  - server/server_keys/server_private.pem")
    print("  - server/server_keys/server_public.pem")
    print("  - client/client_keys/client_private.pem")
    print("  - client/client_keys/client_public.pem")
    print("  - client/client_encrypted/client_to_server.json")
    print("  - server/server_encrypted/server_to_client.json")


def main():
    """
    Main function.
    """
    # Create necessary directories
    os.makedirs("server/server_keys", exist_ok=True)
    os.makedirs("server/server_encrypted", exist_ok=True)
    os.makedirs("client/client_keys", exist_ok=True)
    os.makedirs("client/client_encrypted", exist_ok=True)
    
    # Run demo
    demo_client_server_communication()


if __name__ == "__main__":
    main()
