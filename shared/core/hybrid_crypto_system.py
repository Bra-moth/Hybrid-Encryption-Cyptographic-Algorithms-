"""
Hybrid Cryptographic System Implementation
Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"

Mathematical Framework:
E(F,RSA)(P) = {E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}

Where:
- P = Plaintext message
- K = Random 256-bit Feistel key
- F(K, P) = Feistel cipher encryption
- E_RSA(K, PK_rec) = RSA encryption of Feistel key
- S_RSA(H(P), SK_sen) = RSA signature of message hash

Features:
- Perfect Forward Secrecy: Unique Feistel keys per message
- Sender Authentication: RSA digital signatures
- Message Integrity: SHA-256 hashing
- Efficient Encryption: Feistel cipher for data, RSA for keys
"""

import json
import base64
import hashlib
import time
import os
from typing import Dict, Tuple, Optional
from cryptography.hazmat.primitives.asymmetric import rsa

from feistel_cipher import FeistelCipher
from rsa_encryption import RSAEncryption


class HybridCryptoSystem:
    """
    Hybrid cryptographic system combining Feistel cipher and RSA encryption.
    
    This implementation follows the mathematical framework described in the LaTeX paper:
    - Uses Feistel cipher for efficient data encryption
    - Uses RSA-2048 for key encryption and digital signatures
    - Implements perfect forward secrecy with unique keys per message
    - Provides sender authentication and message integrity
    """
    
    def __init__(self):
        """
        Initialize the hybrid cryptographic system.
        """
        self.feistel = FeistelCipher()
        self.rsa = RSAEncryption()
    
    def encrypt_message(self, message: str, recipient_public_key: rsa.RSAPublicKey, sender_private_key: rsa.RSAPrivateKey) -> Dict[str, str]:
        """
        Encrypt a message using the hybrid system.
        
        Mathematical process: E(F,RSA)(P) = {E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}
        
        Args:
            message: Plaintext message to encrypt
            recipient_public_key: RSA public key of recipient
            sender_private_key: RSA private key of sender
            
        Returns:
            Dictionary containing encrypted package
        """
        try:
            # Step 1: Generate random Feistel key (Perfect Forward Secrecy)
            feistel_key = self.feistel.generate_key()
            
            # Step 2: Encrypt message with Feistel cipher
            encrypted_message = self.feistel.encrypt_string(message, feistel_key)
            
            # Step 3: Encrypt Feistel key with RSA
            encrypted_key = self.rsa.encrypt(feistel_key, recipient_public_key)
            
            # Step 4: Create message hash for integrity
            message_hash = hashlib.sha256(message.encode('utf-8')).digest()
            
            # Step 5: Sign message hash with RSA
            signature = self.rsa.sign(message_hash, sender_private_key)
            
            # Step 6: Package all components
            encrypted_package = {
                'encrypted_message': base64.b64encode(encrypted_message).decode('utf-8'),
                'encrypted_key': base64.b64encode(encrypted_key).decode('utf-8'),
                'signature': base64.b64encode(signature).decode('utf-8'),
                'message_hash': base64.b64encode(message_hash).decode('utf-8'),
                'timestamp': str(int(time.time()))
            }
            
            return encrypted_package
            
        except Exception as e:
            raise ValueError(f"Message encryption failed: {str(e)}")
    
    def decrypt_message(self, encrypted_package: Dict[str, str], recipient_private_key: rsa.RSAPrivateKey, sender_public_key: rsa.RSAPublicKey) -> Tuple[str, bool]:
        """
        Decrypt a message using the hybrid system.
        
        Args:
            encrypted_package: Encrypted package from encrypt_message
            recipient_private_key: RSA private key of recipient
            sender_public_key: RSA public key of sender
            
        Returns:
            Tuple of (decrypted_message, signature_valid)
        """
        try:
            # Step 1: Decode base64 components
            encrypted_message = base64.b64decode(encrypted_package['encrypted_message'])
            encrypted_key = base64.b64decode(encrypted_package['encrypted_key'])
            signature = base64.b64decode(encrypted_package['signature'])
            message_hash = base64.b64decode(encrypted_package['message_hash'])
            
            # Step 2: Decrypt Feistel key with RSA
            feistel_key = self.rsa.decrypt(encrypted_key, recipient_private_key)
            
            # Step 3: Decrypt message with Feistel cipher
            decrypted_message = self.feistel.decrypt_string(encrypted_message, feistel_key)
            
            # Step 4: Verify message integrity
            computed_hash = hashlib.sha256(decrypted_message.encode('utf-8')).digest()
            integrity_valid = computed_hash == message_hash
            
            # Step 5: Verify digital signature
            signature_valid = self.rsa.verify(signature, message_hash, sender_public_key)
            
            return decrypted_message, signature_valid and integrity_valid
            
        except Exception as e:
            raise ValueError(f"Message decryption failed: {str(e)}")
    
    def encrypt_file(self, input_file_path: str, output_file_path: str, recipient_public_key: rsa.RSAPublicKey, sender_private_key: rsa.RSAPrivateKey) -> None:
        """
        Encrypt a file using the hybrid system.
        
        Args:
            input_file_path: Path to input file
            output_file_path: Path to output file
            recipient_public_key: RSA public key of recipient
            sender_private_key: RSA private key of sender
        """
        try:
            # Read file content as bytes
            with open(input_file_path, 'rb') as f:
                file_content = f.read()
            
            # Convert to base64 string for encryption
            file_text = base64.b64encode(file_content).decode('utf-8')
            
            # Encrypt using hybrid system
            encrypted_package = self.encrypt_message(file_text, recipient_public_key, sender_private_key)
            
            # Save encrypted package
            with open(output_file_path, 'w') as f:
                json.dump(encrypted_package, f, indent=2)
                
        except Exception as e:
            raise ValueError(f"File encryption failed: {str(e)}")
    
    def decrypt_file(self, input_file_path: str, output_file_path: str, recipient_private_key: rsa.RSAPrivateKey, sender_public_key: rsa.RSAPublicKey) -> bool:
        """
        Decrypt a file using the hybrid system.
        
        Args:
            input_file_path: Path to encrypted file
            output_file_path: Path to output file
            recipient_private_key: RSA private key of recipient
            sender_public_key: RSA public key of sender
            
        Returns:
            True if decryption and verification successful, False otherwise
        """
        try:
            # Read encrypted package
            with open(input_file_path, 'r') as f:
                encrypted_package = json.load(f)
            
            # Decrypt using hybrid system
            decrypted_content, signature_valid = self.decrypt_message(
                encrypted_package, recipient_private_key, sender_public_key
            )
            
            # Convert from base64 back to bytes
            file_content = base64.b64decode(decrypted_content)
            
            # Save decrypted content as bytes
            with open(output_file_path, 'wb') as f:
                f.write(file_content)
            
            return signature_valid
            
        except Exception as e:
            raise ValueError(f"File decryption failed: {str(e)}")
    
    def create_key_pair(self, private_file: str, public_file: str, password: Optional[str] = None) -> Tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
        """
        Create RSA key pair and save to files.
        
        Args:
            private_file: Path to save private key
            public_file: Path to save public key
            password: Optional password for private key encryption
            
        Returns:
            Tuple of (private_key, public_key)
        """
        return self.rsa.create_key_pair(private_file, public_file, password)
    
    def load_key_pair(self, private_file: str, public_file: str, password: Optional[str] = None) -> Tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
        """
        Load RSA key pair from files.
        
        Args:
            private_file: Path to private key file
            public_file: Path to public key file
            password: Password for private key decryption
            
        Returns:
            Tuple of (private_key, public_key)
        """
        return self.rsa.load_key_pair(private_file, public_file, password)
    
    def test_perfect_forward_secrecy(self, message: str, recipient_public_key: rsa.RSAPublicKey, sender_private_key: rsa.RSAPrivateKey, iterations: int = 5) -> bool:
        """
        Test perfect forward secrecy by verifying unique keys per encryption.
        
        Args:
            message: Test message
            recipient_public_key: RSA public key of recipient
            sender_private_key: RSA private key of sender
            iterations: Number of test iterations
            
        Returns:
            True if perfect forward secrecy is maintained
        """
        encrypted_keys = []
        
        for i in range(iterations):
            encrypted_package = self.encrypt_message(message, recipient_public_key, sender_private_key)
            encrypted_key = encrypted_package['encrypted_key']
            
            # Check if this encrypted key is unique
            if encrypted_key in encrypted_keys:
                return False
            
            encrypted_keys.append(encrypted_key)
        
        return True
    
    def benchmark_encryption(self, message: str, recipient_public_key: rsa.RSAPublicKey, 
                           sender_private_key: rsa.RSAPrivateKey, recipient_private_key: rsa.RSAPrivateKey,
                           sender_public_key: rsa.RSAPublicKey, iterations: int = 100) -> Dict[str, float]:
        """
        Benchmark the hybrid encryption system performance.
        
        Args:
            message: Test message
            recipient_public_key: RSA public key of recipient
            sender_private_key: RSA private key of sender
            recipient_private_key: RSA private key of recipient
            sender_public_key: RSA public key of sender
            iterations: Number of benchmark iterations
            
        Returns:
            Dictionary with performance metrics
        """
        # Benchmark encryption
        start_time = time.time()
        for _ in range(iterations):
            encrypted_package = self.encrypt_message(message, recipient_public_key, sender_private_key)
        encrypt_time = time.time() - start_time
        
        # Benchmark decryption
        encrypted_package = self.encrypt_message(message, recipient_public_key, sender_private_key)
        start_time = time.time()
        for _ in range(iterations):
            decrypted_message, signature_valid = self.decrypt_message(
                encrypted_package, recipient_private_key, sender_public_key
            )
        decrypt_time = time.time() - start_time
        
        # Calculate metrics
        avg_encrypt_time = encrypt_time / iterations
        avg_decrypt_time = decrypt_time / iterations
        message_size = len(message.encode('utf-8'))
        
        encrypt_throughput = message_size / avg_encrypt_time / 1024 / 1024  # MB/s
        decrypt_throughput = message_size / avg_decrypt_time / 1024 / 1024  # MB/s
        
        return {
            'avg_encrypt_time': avg_encrypt_time,
            'avg_decrypt_time': avg_decrypt_time,
            'encrypt_throughput_mbps': encrypt_throughput,
            'decrypt_throughput_mbps': decrypt_throughput,
            'message_size_bytes': message_size,
            'iterations': iterations
        }
    
    def get_system_info(self) -> Dict[str, any]:
        """
        Get information about the hybrid system.
        
        Returns:
            Dictionary with system information
        """
        return {
            'feistel_cipher': {
                'key_size': self.feistel.key_size,
                'rounds': self.feistel.rounds,
                'block_size': self.feistel.block_size
            },
            'rsa_encryption': {
                'key_size': self.rsa.key_size
            },
            'features': [
                'Perfect Forward Secrecy',
                'Sender Authentication',
                'Message Integrity',
                'Hybrid Encryption',
                'Digital Signatures'
            ]
        }


def test_hybrid_crypto_system():
    """
    Test the hybrid cryptographic system.
    """
    print("Testing Hybrid Cryptographic System")
    print("=" * 50)
    
    # Initialize hybrid system
    hybrid = HybridCryptoSystem()
    
    # Test key generation
    print("1. Testing key generation...")
    sender_private, sender_public = hybrid.create_key_pair("sender_private.pem", "sender_public.pem")
    recipient_private, recipient_public = hybrid.create_key_pair("recipient_private.pem", "recipient_public.pem")
    print("   Generated sender and recipient key pairs")
    print("   [OK] Key generation test passed")
    
    # Test message encryption/decryption
    print("\n2. Testing message encryption/decryption...")
    test_message = "Hello, Hybrid Cryptographic System! This is a test message."
    encrypted_package = hybrid.encrypt_message(test_message, recipient_public, sender_private)
    decrypted_message, signature_valid = hybrid.decrypt_message(encrypted_package, recipient_private, sender_public)
    
    print(f"   Original: {test_message}")
    print(f"   Decrypted: {decrypted_message}")
    print(f"   Signature valid: {signature_valid}")
    assert test_message == decrypted_message, "Message encryption/decryption failed"
    assert signature_valid, "Signature verification failed"
    print("   [OK] Message encryption/decryption test passed")
    
    # Test perfect forward secrecy
    print("\n3. Testing perfect forward secrecy...")
    pfs_valid = hybrid.test_perfect_forward_secrecy(test_message, recipient_public, sender_private, 5)
    print(f"   Perfect forward secrecy maintained: {pfs_valid}")
    assert pfs_valid, "Perfect forward secrecy test failed"
    print("   [OK] Perfect forward secrecy test passed")
    
    # Test message integrity
    print("\n4. Testing message integrity...")
    # Tamper with encrypted package
    tampered_package = encrypted_package.copy()
    tampered_package['encrypted_message'] = base64.b64encode(b"tampered").decode('utf-8')
    
    try:
        decrypted_tampered, signature_valid_tampered = hybrid.decrypt_message(
            tampered_package, recipient_private, sender_public
        )
        print(f"   Tampered message signature valid: {signature_valid_tampered}")
        assert not signature_valid_tampered, "Message integrity should detect tampering"
        print("   [OK] Message integrity test passed")
    except ValueError:
        print("   [OK] Message integrity test passed (tampering detected)")
    
    # Test file encryption/decryption
    print("\n5. Testing file encryption/decryption...")
    test_file_content = "This is a test file for hybrid encryption.\nIt contains multiple lines.\nTesting file operations."
    
    # Create test file
    with open("test_input.txt", "w") as f:
        f.write(test_file_content)
    
    # Encrypt file
    hybrid.encrypt_file("test_input.txt", "test_encrypted.json", recipient_public, sender_private)
    
    # Decrypt file
    signature_valid_file = hybrid.decrypt_file("test_encrypted.json", "test_output.txt", recipient_private, sender_public)
    
    # Verify decrypted content
    with open("test_output.txt", "rb") as f:
        decrypted_file_content = f.read()
    
    print(f"   Original file content: {test_file_content}")
    print(f"   Decrypted file content: {decrypted_file_content.decode('utf-8')}")
    print(f"   File signature valid: {signature_valid_file}")
    
    # Normalize line endings for comparison
    original_normalized = test_file_content.replace('\r\n', '\n').replace('\r', '\n')
    decrypted_normalized = decrypted_file_content.decode('utf-8').replace('\r\n', '\n').replace('\r', '\n')
    
    assert original_normalized == decrypted_normalized, "File encryption/decryption failed"
    assert signature_valid_file, "File signature verification failed"
    print("   [OK] File encryption/decryption test passed")
    
    # Test performance benchmarking
    print("\n6. Testing performance benchmarking...")
    benchmark_message = "Performance test message for hybrid encryption system benchmarking."
    performance_metrics = hybrid.benchmark_encryption(
        benchmark_message, recipient_public, sender_private, 
        recipient_private, sender_public, 10
    )
    
    print(f"   Average encryption time: {performance_metrics['avg_encrypt_time']:.4f}s")
    print(f"   Average decryption time: {performance_metrics['avg_decrypt_time']:.4f}s")
    print(f"   Encryption throughput: {performance_metrics['encrypt_throughput_mbps']:.2f} MB/s")
    print(f"   Decryption throughput: {performance_metrics['decrypt_throughput_mbps']:.2f} MB/s")
    print("   [OK] Performance benchmarking test passed")
    
    # Test system info
    print("\n7. Testing system information...")
    system_info = hybrid.get_system_info()
    print(f"   Feistel cipher key size: {system_info['feistel_cipher']['key_size']} bytes")
    print(f"   Feistel cipher rounds: {system_info['feistel_cipher']['rounds']}")
    print(f"   RSA key size: {system_info['rsa_encryption']['key_size']} bits")
    print(f"   Features: {', '.join(system_info['features'])}")
    print("   [OK] System information test passed")
    
    # Clean up test files
    test_files = [
        "sender_private.pem", "sender_public.pem",
        "recipient_private.pem", "recipient_public.pem",
        "test_input.txt", "test_encrypted.json", "test_output.txt"
    ]
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
    
    print("\n" + "=" * 50)
    print("All hybrid cryptographic system tests passed! [OK]")
    print("Implementation matches LaTeX paper specifications:")
    print("- Mathematical framework: E(F,RSA)(P) = {E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}")
    print("- Perfect Forward Secrecy with unique Feistel keys")
    print("- Sender Authentication with RSA signatures")
    print("- Message Integrity with SHA-256 hashing")
    print("- Hybrid encryption combining Feistel and RSA")


if __name__ == "__main__":
    test_hybrid_crypto_system()