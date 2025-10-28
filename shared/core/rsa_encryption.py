"""
RSA Encryption Implementation
Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"

Mathematical Framework:
- Key Size: 2048 bits
- Encryption: OAEP padding with SHA-256
- Signatures: PSS padding with SHA-256
- Key Management: PEM serialization with optional password protection

Mathematical Definition:
- Encryption: C = M^e mod n (with OAEP padding)
- Decryption: M = C^d mod n (with OAEP unpadding)
- Signature: S = H(M)^d mod n (with PSS padding)
- Verification: H(M) = S^e mod n (with PSS verification)
"""

import os
import time
from typing import Tuple, Optional
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend


class RSAEncryption:
    """
    RSA-2048 implementation with OAEP encryption and PSS signatures.
    
    Based on the mathematical framework described in the LaTeX paper:
    - 2048-bit keys for modern security standards
    - OAEP padding for encryption security
    - PSS padding for signature security
    - SHA-256 for hash functions
    """
    
    def __init__(self, key_size: int = 2048):
        """
        Initialize RSA encryption with specified key size.
        
        Args:
            key_size: RSA key size in bits (default: 2048)
        """
        self.key_size = key_size
        
        # Validate key size according to LaTeX specifications
        if key_size != 2048:
            raise ValueError("Key size must be 2048 bits as per LaTeX specifications")
    
    def create_key_pair(self, private_file: str, public_file: str, password: Optional[str] = None) -> Tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
        """
        Generate RSA key pair and save to files.
        
        Args:
            private_file: Path to save private key
            public_file: Path to save public key
            password: Optional password for private key encryption
            
        Returns:
            Tuple of (private_key, public_key)
        """
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,  # Standard RSA exponent
            key_size=self.key_size,
            backend=default_backend()
        )
        
        # Get public key
        public_key = private_key.public_key()
        
        # Serialize and save private key
        private_pem = self._serialize_private_key(private_key, password)
        with open(private_file, 'wb') as f:
            f.write(private_pem)
        
        # Serialize and save public key
        public_pem = self._serialize_public_key(public_key)
        with open(public_file, 'wb') as f:
            f.write(public_pem)
        
        return private_key, public_key
    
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
        # Load private key
        with open(private_file, 'rb') as f:
            private_pem = f.read()
        
        private_key = self._deserialize_private_key(private_pem, password)
        
        # Load public key
        with open(public_file, 'rb') as f:
            public_pem = f.read()
        
        public_key = self._deserialize_public_key(public_pem)
        
        return private_key, public_key
    
    def _serialize_private_key(self, private_key: rsa.RSAPrivateKey, password: Optional[str] = None) -> bytes:
        """
        Serialize private key to PEM format.
        
        Args:
            private_key: RSA private key
            password: Optional password for encryption
            
        Returns:
            PEM-encoded private key
        """
        encryption_algorithm = serialization.NoEncryption()
        if password:
            encryption_algorithm = serialization.BestAvailableEncryption(password.encode())
        
        return private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=encryption_algorithm
        )
    
    def _serialize_public_key(self, public_key: rsa.RSAPublicKey) -> bytes:
        """
        Serialize public key to PEM format.
        
        Args:
            public_key: RSA public key
            
        Returns:
            PEM-encoded public key
        """
        return public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    
    def _deserialize_private_key(self, private_pem: bytes, password: Optional[str] = None) -> rsa.RSAPrivateKey:
        """
        Deserialize private key from PEM format.
        
        Args:
            private_pem: PEM-encoded private key
            password: Password for decryption
            
        Returns:
            RSA private key
        """
        password_bytes = password.encode() if password else None
        
        return serialization.load_pem_private_key(
            private_pem,
            password=password_bytes,
            backend=default_backend()
        )
    
    def _deserialize_public_key(self, public_pem: bytes) -> rsa.RSAPublicKey:
        """
        Deserialize public key from PEM format.
        
        Args:
            public_pem: PEM-encoded public key
            
        Returns:
            RSA public key
        """
        return serialization.load_pem_public_key(
            public_pem,
            backend=default_backend()
        )
    
    def encrypt(self, plaintext: bytes, public_key: rsa.RSAPublicKey) -> bytes:
        """
        Encrypt data using RSA with OAEP padding.
        
        Mathematical process: C = M^e mod n (with OAEP padding)
        
        Args:
            plaintext: Data to encrypt
            public_key: RSA public key
            
        Returns:
            Encrypted data
        """
        try:
            ciphertext = public_key.encrypt(
                plaintext,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            return ciphertext
        except Exception as e:
            raise ValueError(f"RSA encryption failed: {str(e)}")
    
    def decrypt(self, ciphertext: bytes, private_key: rsa.RSAPrivateKey) -> bytes:
        """
        Decrypt data using RSA with OAEP unpadding.
        
        Mathematical process: M = C^d mod n (with OAEP unpadding)
        
        Args:
            ciphertext: Encrypted data
            private_key: RSA private key
            
        Returns:
            Decrypted data
        """
        try:
            plaintext = private_key.decrypt(
                ciphertext,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )
            return plaintext
        except Exception as e:
            raise ValueError(f"RSA decryption failed: {str(e)}")
    
    def sign(self, message: bytes, private_key: rsa.RSAPrivateKey) -> bytes:
        """
        Sign a message using RSA with PSS padding.
        
        Mathematical process: S = H(M)^d mod n (with PSS padding)
        
        Args:
            message: Message to sign
            private_key: RSA private key
            
        Returns:
            Digital signature
        """
        try:
            signature = private_key.sign(
                message,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return signature
        except Exception as e:
            raise ValueError(f"RSA signing failed: {str(e)}")
    
    def verify(self, signature: bytes, message: bytes, public_key: rsa.RSAPublicKey) -> bool:
        """
        Verify a message signature using RSA with PSS verification.
        
        Mathematical process: H(M) = S^e mod n (with PSS verification)
        
        Args:
            signature: Digital signature
            message: Original message
            public_key: RSA public key
            
        Returns:
            True if signature is valid, False otherwise
        """
        try:
            public_key.verify(
                signature,
                message,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except Exception:
            return False
    
    def get_key_info(self, key: rsa.RSAPrivateKey) -> dict:
        """
        Get information about an RSA key.
        
        Args:
            key: RSA private or public key
            
        Returns:
            Dictionary with key information
        """
        if isinstance(key, rsa.RSAPrivateKey):
            public_key = key.public_key()
            return {
                'type': 'private',
                'key_size': key.key_size,
                'public_exponent': key.public_key().public_numbers().e,
                'modulus': key.public_key().public_numbers().n
            }
        else:
            return {
                'type': 'public',
                'key_size': key.key_size,
                'public_exponent': key.public_numbers().e,
                'modulus': key.public_numbers().n
            }
    
    def encrypt_file(self, input_file: str, output_file: str, public_key: rsa.RSAPublicKey) -> None:
        """
        Encrypt a file using RSA.
        
        Args:
            input_file: Path to input file
            output_file: Path to output file
            public_key: RSA public key
        """
        with open(input_file, 'rb') as f:
            plaintext = f.read()
        
        ciphertext = self.encrypt(plaintext, public_key)
        
        with open(output_file, 'wb') as f:
            f.write(ciphertext)
    
    def decrypt_file(self, input_file: str, output_file: str, private_key: rsa.RSAPrivateKey) -> None:
        """
        Decrypt a file using RSA.
        
        Args:
            input_file: Path to encrypted file
            output_file: Path to output file
            private_key: RSA private key
        """
        with open(input_file, 'rb') as f:
            ciphertext = f.read()
        
        plaintext = self.decrypt(ciphertext, private_key)
        
        with open(output_file, 'wb') as f:
            f.write(plaintext)


def test_rsa_encryption():
    """
    Test the RSA encryption implementation.
    """
    print("Testing RSA Encryption Implementation")
    print("=" * 50)
    
    # Initialize RSA
    rsa_crypto = RSAEncryption()
    
    # Test key generation
    print("1. Testing key generation...")
    private_key, public_key = rsa_crypto.create_key_pair("test_private.pem", "test_public.pem")
    print(f"   Generated {rsa_crypto.key_size}-bit RSA key pair")
    
    # Get key information
    key_info = rsa_crypto.get_key_info(private_key)
    print(f"   Key size: {key_info['key_size']} bits")
    print(f"   Public exponent: {key_info['public_exponent']}")
    print("   [OK] Key generation test passed")
    
    # Test encryption/decryption
    print("\n2. Testing encryption/decryption...")
    test_message = b"Hello, RSA encryption world!"
    encrypted = rsa_crypto.encrypt(test_message, public_key)
    decrypted = rsa_crypto.decrypt(encrypted, private_key)
    print(f"   Original: {test_message}")
    print(f"   Decrypted: {decrypted}")
    assert test_message == decrypted, "RSA encryption/decryption failed"
    print("   [OK] Encryption/decryption test passed")
    
    # Test digital signatures
    print("\n3. Testing digital signatures...")
    message_to_sign = b"This is a message to sign with RSA"
    signature = rsa_crypto.sign(message_to_sign, private_key)
    is_valid = rsa_crypto.verify(signature, message_to_sign, public_key)
    print(f"   Message: {message_to_sign}")
    print(f"   Signature valid: {is_valid}")
    assert is_valid, "RSA signature verification failed"
    print("   [OK] Digital signature test passed")
    
    # Test signature tampering detection
    print("\n4. Testing signature tampering detection...")
    tampered_message = b"This is a tampered message"
    is_valid_tampered = rsa_crypto.verify(signature, tampered_message, public_key)
    print(f"   Tampered message signature valid: {is_valid_tampered}")
    assert not is_valid_tampered, "RSA signature should detect tampering"
    print("   [OK] Tampering detection test passed")
    
    # Test key loading
    print("\n5. Testing key loading...")
    loaded_private, loaded_public = rsa_crypto.load_key_pair("test_private.pem", "test_public.pem")
    
    # Test with loaded keys
    test_data = b"Testing with loaded keys"
    encrypted_loaded = rsa_crypto.encrypt(test_data, loaded_public)
    decrypted_loaded = rsa_crypto.decrypt(encrypted_loaded, loaded_private)
    assert test_data == decrypted_loaded, "Key loading test failed"
    print("   [OK] Key loading test passed")
    
    # Test password-protected keys
    print("\n6. Testing password-protected keys...")
    password = "test_password_123"
    private_protected, public_protected = rsa_crypto.create_key_pair(
        "test_private_protected.pem", "test_public_protected.pem", password
    )
    
    # Load password-protected key
    loaded_private_protected, loaded_public_protected = rsa_crypto.load_key_pair(
        "test_private_protected.pem", "test_public_protected.pem", password
    )
    
    # Test with password-protected keys
    test_protected = b"Testing password-protected keys"
    encrypted_protected = rsa_crypto.encrypt(test_protected, loaded_public_protected)
    decrypted_protected = rsa_crypto.decrypt(encrypted_protected, loaded_private_protected)
    assert test_protected == decrypted_protected, "Password-protected key test failed"
    print("   [OK] Password-protected key test passed")
    
    # Test performance
    print("\n7. Testing performance...")
    test_data_large = b"A" * 100  # 100 bytes (max for RSA-2048 with OAEP)
    
    start_time = time.time()
    encrypted_large = rsa_crypto.encrypt(test_data_large, public_key)
    encrypt_time = time.time() - start_time
    
    start_time = time.time()
    decrypted_large = rsa_crypto.decrypt(encrypted_large, private_key)
    decrypt_time = time.time() - start_time
    
    throughput_encrypt = len(test_data_large) / encrypt_time / 1024  # KB/s
    throughput_decrypt = len(test_data_large) / decrypt_time / 1024  # KB/s
    
    print(f"   Encryption time: {encrypt_time:.4f}s")
    print(f"   Decryption time: {decrypt_time:.4f}s")
    print(f"   Encryption throughput: {throughput_encrypt:.2f} KB/s")
    print(f"   Decryption throughput: {throughput_decrypt:.2f} KB/s")
    
    assert test_data_large == decrypted_large, "Large data test failed"
    print("   [OK] Performance test passed")
    
    # Clean up test files
    import os
    test_files = ["test_private.pem", "test_public.pem", "test_private_protected.pem", "test_public_protected.pem"]
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
    
    print("\n" + "=" * 50)
    print("All RSA encryption tests passed! [OK]")
    print("Implementation matches LaTeX paper specifications:")
    print("- 2048-bit RSA keys")
    print("- OAEP padding for encryption")
    print("- PSS padding for signatures")
    print("- SHA-256 for hash functions")
    print("- PEM serialization with optional password protection")


if __name__ == "__main__":
    test_rsa_encryption()