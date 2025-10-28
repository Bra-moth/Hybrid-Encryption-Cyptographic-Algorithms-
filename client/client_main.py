"""
Hybrid Cryptographic System - Client Component
Client-side implementation for the hybrid cryptographic system.

Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"
"""

import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path

# Add shared core modules to path
sys.path.append(str(Path(__file__).parent.parent / "shared" / "core"))

from hybrid_crypto_system import HybridCryptoSystem


class CryptoClient:
    """
    Client component for the hybrid cryptographic system.
    Handles client-side cryptographic operations and key management.
    """
    
    def __init__(self, client_id: str = "client_001"):
        """
        Initialize the crypto client.
        
        Args:
            client_id: Unique identifier for this client instance
        """
        self.client_id = client_id
        self.hybrid = HybridCryptoSystem()
        self.client_private = None
        self.client_public = None
        
        # Client directories
        self.keys_dir = Path(__file__).parent / "keys"
        self.encrypted_dir = Path(__file__).parent / "encrypted"
        self.scripts_dir = Path(__file__).parent / "scripts"
        
        # Ensure directories exist
        self.keys_dir.mkdir(exist_ok=True)
        self.encrypted_dir.mkdir(exist_ok=True)
        self.scripts_dir.mkdir(exist_ok=True)
        
        # Load or generate client keys
        self.load_or_generate_keys()
    
    def load_or_generate_keys(self):
        """
        Load existing client keys or generate new ones.
        """
        private_key_file = self.keys_dir / "client_private.pem"
        public_key_file = self.keys_dir / "client_public.pem"
        
        try:
            if private_key_file.exists() and public_key_file.exists():
                self.client_private, self.client_public = self.hybrid.load_key_pair(
                    str(private_key_file), str(public_key_file)
                )
                print(f"[CLIENT] Loaded existing keys for client {self.client_id}")
            else:
                self.client_private, self.client_public = self.hybrid.create_key_pair(
                    str(private_key_file), str(public_key_file)
                )
                print(f"[CLIENT] Generated new keys for client {self.client_id}")
        except Exception as e:
            print(f"[CLIENT] Error loading/generating keys: {str(e)}")
            raise
    
    def encrypt_for_server(self, message: str, server_public_key_file: str) -> dict:
        """
        Encrypt a message for the server.
        
        Args:
            message: Message to encrypt
            server_public_key_file: Path to server's public key file
            
        Returns:
            Encrypted package
        """
        try:
            # Load server's public key
            with open(server_public_key_file, 'rb') as f:
                server_public_pem = f.read()
            
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.backends import default_backend
            
            server_public_key = serialization.load_pem_public_key(
                server_public_pem, backend=default_backend()
            )
            
            # Encrypt message
            encrypted_package = self.hybrid.encrypt_message(
                message, server_public_key, self.client_private
            )
            
            # Save encrypted message
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"client_to_server_{timestamp}.json"
            filepath = self.encrypted_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(encrypted_package, f, indent=2)
            
            print(f"[CLIENT] Message encrypted and saved to {filename}")
            return encrypted_package
            
        except Exception as e:
            print(f"[CLIENT] Error encrypting message: {str(e)}")
            raise
    
    def decrypt_from_server(self, encrypted_package: dict, server_public_key_file: str) -> tuple:
        """
        Decrypt a message from the server.
        
        Args:
            encrypted_package: Encrypted message package
            server_public_key_file: Path to server's public key file
            
        Returns:
            Tuple of (decrypted_message, signature_valid)
        """
        try:
            # Load server's public key
            with open(server_public_key_file, 'rb') as f:
                server_public_pem = f.read()
            
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.backends import default_backend
            
            server_public_key = serialization.load_pem_public_key(
                server_public_pem, backend=default_backend()
            )
            
            # Decrypt message
            decrypted_message, signature_valid = self.hybrid.decrypt_message(
                encrypted_package, self.client_private, server_public_key
            )
            
            print(f"[CLIENT] Message decrypted successfully. Signature valid: {signature_valid}")
            return decrypted_message, signature_valid
            
        except Exception as e:
            print(f"[CLIENT] Error decrypting message: {str(e)}")
            raise
    
    def get_client_info(self) -> dict:
        """
        Get client information.
        
        Returns:
            Dictionary with client information
        """
        return {
            'client_id': self.client_id,
            'client_public_key_file': str(self.keys_dir / "client_public.pem"),
            'keys_directory': str(self.keys_dir),
            'encrypted_directory': str(self.encrypted_dir),
            'scripts_directory': str(self.scripts_dir),
            'status': 'active',
            'uptime': time.time()
        }
    
    def list_encrypted_messages(self) -> list:
        """
        List all encrypted messages in the client's encrypted directory.
        
        Returns:
            List of encrypted message files
        """
        encrypted_files = []
        for file_path in self.encrypted_dir.glob("*.json"):
            encrypted_files.append({
                'filename': file_path.name,
                'filepath': str(file_path),
                'size': file_path.stat().st_size,
                'modified': datetime.fromtimestamp(file_path.stat().st_mtime)
            })
        return encrypted_files


def main():
    """
    Main function for client operations.
    """
    print("Hybrid Cryptographic System - Client Component")
    print("=" * 50)
    
    # Initialize client
    client = CryptoClient("main_client")
    
    # Display client info
    info = client.get_client_info()
    print(f"Client ID: {info['client_id']}")
    print(f"Public Key: {info['client_public_key_file']}")
    print(f"Status: {info['status']}")
    
    # List encrypted messages
    messages = client.list_encrypted_messages()
    print(f"\nEncrypted Messages ({len(messages)}):")
    for msg in messages:
        print(f"  - {msg['filename']} ({msg['size']} bytes)")
    
    print("\nClient ready for cryptographic operations!")


if __name__ == "__main__":
    main()
