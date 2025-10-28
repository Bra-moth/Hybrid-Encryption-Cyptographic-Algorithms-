"""
Hybrid Cryptographic System - Server Component
Server-side implementation for the hybrid cryptographic system.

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


class CryptoServer:
    """
    Server component for the hybrid cryptographic system.
    Handles server-side cryptographic operations and key management.
    """
    
    def __init__(self, server_id: str = "server_001"):
        """
        Initialize the crypto server.
        
        Args:
            server_id: Unique identifier for this server instance
        """
        self.server_id = server_id
        self.hybrid = HybridCryptoSystem()
        self.server_private = None
        self.server_public = None
        
        # Server directories
        self.keys_dir = Path(__file__).parent / "keys"
        self.encrypted_dir = Path(__file__).parent / "encrypted"
        self.scripts_dir = Path(__file__).parent / "scripts"
        
        # Ensure directories exist
        self.keys_dir.mkdir(exist_ok=True)
        self.encrypted_dir.mkdir(exist_ok=True)
        self.scripts_dir.mkdir(exist_ok=True)
        
        # Load or generate server keys
        self.load_or_generate_keys()
    
    def load_or_generate_keys(self):
        """
        Load existing server keys or generate new ones.
        """
        private_key_file = self.keys_dir / "server_private.pem"
        public_key_file = self.keys_dir / "server_public.pem"
        
        try:
            if private_key_file.exists() and public_key_file.exists():
                self.server_private, self.server_public = self.hybrid.load_key_pair(
                    str(private_key_file), str(public_key_file)
                )
                print(f"[SERVER] Loaded existing keys for server {self.server_id}")
            else:
                self.server_private, self.server_public = self.hybrid.create_key_pair(
                    str(private_key_file), str(public_key_file)
                )
                print(f"[SERVER] Generated new keys for server {self.server_id}")
        except Exception as e:
            print(f"[SERVER] Error loading/generating keys: {str(e)}")
            raise
    
    def encrypt_for_client(self, message: str, client_public_key_file: str) -> dict:
        """
        Encrypt a message for a specific client.
        
        Args:
            message: Message to encrypt
            client_public_key_file: Path to client's public key file
            
        Returns:
            Encrypted package
        """
        try:
            # Load client's public key
            with open(client_public_key_file, 'rb') as f:
                client_public_pem = f.read()
            
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.backends import default_backend
            
            client_public_key = serialization.load_pem_public_key(
                client_public_pem, backend=default_backend()
            )
            
            # Encrypt message
            encrypted_package = self.hybrid.encrypt_message(
                message, client_public_key, self.server_private
            )
            
            # Save encrypted message
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"server_to_client_{timestamp}.json"
            filepath = self.encrypted_dir / filename
            
            with open(filepath, 'w') as f:
                json.dump(encrypted_package, f, indent=2)
            
            print(f"[SERVER] Message encrypted and saved to {filename}")
            return encrypted_package
            
        except Exception as e:
            print(f"[SERVER] Error encrypting message: {str(e)}")
            raise
    
    def decrypt_from_client(self, encrypted_package: dict, client_public_key_file: str) -> tuple:
        """
        Decrypt a message from a client.
        
        Args:
            encrypted_package: Encrypted message package
            client_public_key_file: Path to client's public key file
            
        Returns:
            Tuple of (decrypted_message, signature_valid)
        """
        try:
            # Load client's public key
            with open(client_public_key_file, 'rb') as f:
                client_public_pem = f.read()
            
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.backends import default_backend
            
            client_public_key = serialization.load_pem_public_key(
                client_public_pem, backend=default_backend()
            )
            
            # Decrypt message
            decrypted_message, signature_valid = self.hybrid.decrypt_message(
                encrypted_package, self.server_private, client_public_key
            )
            
            print(f"[SERVER] Message decrypted successfully. Signature valid: {signature_valid}")
            return decrypted_message, signature_valid
            
        except Exception as e:
            print(f"[SERVER] Error decrypting message: {str(e)}")
            raise
    
    def get_server_info(self) -> dict:
        """
        Get server information.
        
        Returns:
            Dictionary with server information
        """
        return {
            'server_id': self.server_id,
            'server_public_key_file': str(self.keys_dir / "server_public.pem"),
            'keys_directory': str(self.keys_dir),
            'encrypted_directory': str(self.encrypted_dir),
            'scripts_directory': str(self.scripts_dir),
            'status': 'active',
            'uptime': time.time()
        }
    
    def list_encrypted_messages(self) -> list:
        """
        List all encrypted messages in the server's encrypted directory.
        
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
    Main function for server operations.
    """
    print("Hybrid Cryptographic System - Server Component")
    print("=" * 50)
    
    # Initialize server
    server = CryptoServer("main_server")
    
    # Display server info
    info = server.get_server_info()
    print(f"Server ID: {info['server_id']}")
    print(f"Public Key: {info['server_public_key_file']}")
    print(f"Status: {info['status']}")
    
    # List encrypted messages
    messages = server.list_encrypted_messages()
    print(f"\nEncrypted Messages ({len(messages)}):")
    for msg in messages:
        print(f"  - {msg['filename']} ({msg['size']} bytes)")
    
    print("\nServer ready for cryptographic operations!")


if __name__ == "__main__":
    main()
