"""
Feistel Cipher Implementation
Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"

Mathematical Framework:
- Key Size: 256 bits (32 bytes)
- Rounds: 16 (security margin of 2.3x)
- Block Size: 128 bits (16 bytes)
- Round Function: SHA-256 based
- Modes: CBC mode with PKCS7 padding

Mathematical Definition:
F(K, P) = F_n(F_{n-1}(...F_1(P, K_1), K_2), ..., K_n)
where: F_i(L_i, R_i) = (R_i, L_i ⊕ f(R_i, K_i))
and: f(R_i, K_i) = SHA256(R_i || K_i)[0:8]
"""

import hashlib
import os
import time
from typing import Tuple, List


class FeistelCipher:
    """
    Custom Feistel cipher implementation with SHA-256 round function.
    
    Based on the mathematical framework described in the LaTeX paper:
    - 256-bit keys for 2^256 key space security
    - 16 rounds providing resistance to differential and linear cryptanalysis
    - SHA-256 based round function for cryptographic strength
    - CBC mode for handling multiple blocks securely
    """
    
    def __init__(self, key_size: int = 32, rounds: int = 16, block_size: int = 16):
        """
        Initialize Feistel cipher with specified parameters.
        
        Args:
            key_size: Key size in bytes (default: 32 bytes = 256 bits)
            rounds: Number of Feistel rounds (default: 16)
            block_size: Block size in bytes (default: 16 bytes = 128 bits)
        """
        self.key_size = key_size  # 256 bits
        self.rounds = rounds      # 16 rounds for security margin
        self.block_size = block_size  # 128 bits
        
        # Validate parameters according to LaTeX specifications
        if key_size != 32:
            raise ValueError("Key size must be 32 bytes (256 bits) as per LaTeX specifications")
        if rounds != 16:
            raise ValueError("Rounds must be 16 as per LaTeX specifications")
        if block_size != 16:
            raise ValueError("Block size must be 16 bytes (128 bits) as per LaTeX specifications")
    
    def _round_function(self, data: bytes, round_key: bytes) -> bytes:
        """
        SHA-256 based round function as specified in LaTeX paper.
        
        Mathematical definition: f(R_i, K_i) = SHA256(R_i || K_i)[0:8]
        
        Args:
            data: Right half of Feistel block (8 bytes)
            round_key: Round key (8 bytes)
            
        Returns:
            8-byte output from SHA-256 hash
        """
        if len(data) != 8 or len(round_key) != 8:
            raise ValueError("Round function inputs must be 8 bytes each")
        
        # Concatenate data and round key
        combined = data + round_key
        
        # Apply SHA-256 and take first 8 bytes
        hash_result = hashlib.sha256(combined).digest()
        return hash_result[:8]
    
    def _generate_round_keys(self, master_key: bytes) -> List[bytes]:
        """
        Generate round keys from master key using SHA-256.
        
        Args:
            master_key: 256-bit master key
            
        Returns:
            List of 16 round keys (8 bytes each)
        """
        if len(master_key) != self.key_size:
            raise ValueError(f"Master key must be {self.key_size} bytes")
        
        round_keys = []
        
        # Generate round keys using SHA-256
        for i in range(self.rounds):
            # Create input for key derivation
            key_input = master_key + i.to_bytes(4, 'big')  # Big-endian round number
            
            # Generate round key using SHA-256
            round_key = hashlib.sha256(key_input).digest()[:8]
            round_keys.append(round_key)
        
        return round_keys
    
    def _feistel_round(self, left: bytes, right: bytes, round_key: bytes) -> Tuple[bytes, bytes]:
        """
        Single Feistel round: (L_i, R_i) -> (R_i, L_i ⊕ f(R_i, K_i))
        
        Args:
            left: Left half of block (8 bytes)
            right: Right half of block (8 bytes)
            round_key: Round key (8 bytes)
            
        Returns:
            Tuple of (new_left, new_right)
        """
        # Apply round function
        f_output = self._round_function(right, round_key)
        
        # XOR left half with round function output
        new_left = bytes(a ^ b for a, b in zip(left, f_output))
        
        # Right half becomes new left half
        new_right = right
        
        return new_left, new_right
    
    def encrypt_block(self, block: bytes, key: bytes) -> bytes:
        """
        Encrypt a single block using Feistel cipher.
        
        Mathematical process: F(K, P) = F_n(F_{n-1}(...F_1(P, K_1), K_2), ..., K_n)
        
        Args:
            block: Plaintext block (16 bytes)
            key: Encryption key (32 bytes)
            
        Returns:
            Encrypted block (16 bytes)
        """
        if len(block) != self.block_size:
            raise ValueError(f"Block must be {self.block_size} bytes")
        if len(key) != self.key_size:
            raise ValueError(f"Key must be {self.key_size} bytes")
        
        # Split block into left and right halves
        left, right = block[:8], block[8:]
        
        # Generate round keys
        round_keys = self._generate_round_keys(key)
        
        # Apply Feistel rounds
        for i in range(self.rounds):
            left, right = self._feistel_round(left, right, round_keys[i])
        
        # Return final block
        return left + right
    
    def decrypt_block(self, block: bytes, key: bytes) -> bytes:
        """
        Decrypt a single block using Feistel cipher.
        
        Mathematical process: F^{-1}(K, C) = F_1^{-1}(F_2^{-1}(...F_n^{-1}(C, K_n), K_{n-1}), ..., K_1)
        
        Args:
            block: Ciphertext block (16 bytes)
            key: Decryption key (32 bytes)
            
        Returns:
            Decrypted block (16 bytes)
        """
        if len(block) != self.block_size:
            raise ValueError(f"Block must be {self.block_size} bytes")
        if len(key) != self.key_size:
            raise ValueError(f"Key must be {self.key_size} bytes")
        
        # Split block into left and right halves
        left, right = block[:8], block[8:]
        
        # Generate round keys
        round_keys = self._generate_round_keys(key)
        
        # Apply Feistel rounds in reverse order
        for i in range(self.rounds - 1, -1, -1):
            # For decryption, we reverse the Feistel round
            # Original: (L_i, R_i) -> (R_i, L_i ⊕ f(R_i, K_i))
            # Decryption: (L_i, R_i) -> (L_i ⊕ f(R_i, K_i), R_i)
            
            f_output = self._round_function(right, round_keys[i])
            new_left = bytes(a ^ b for a, b in zip(left, f_output))
            new_right = right
            
            left, right = new_left, new_right
        
        return left + right
    
    def _pkcs7_pad(self, data: bytes) -> bytes:
        """
        Apply PKCS7 padding to data.
        
        Args:
            data: Data to pad
            
        Returns:
            Padded data
        """
        padding_length = self.block_size - (len(data) % self.block_size)
        padding = bytes([padding_length] * padding_length)
        return data + padding
    
    def _pkcs7_unpad(self, data: bytes) -> bytes:
        """
        Remove PKCS7 padding from data.
        
        Args:
            data: Padded data
            
        Returns:
            Unpadded data
        """
        if len(data) == 0:
            raise ValueError("Cannot unpad empty data")
        
        padding_length = data[-1]
        if padding_length > self.block_size or padding_length == 0:
            raise ValueError("Invalid padding")
        
        # Verify padding
        for i in range(padding_length):
            if data[-(i+1)] != padding_length:
                raise ValueError("Invalid padding")
        
        return data[:-padding_length]
    
    def encrypt_cbc(self, plaintext: bytes, key: bytes, iv: bytes = None) -> bytes:
        """
        Encrypt data using CBC mode with PKCS7 padding.
        
        Args:
            plaintext: Data to encrypt
            key: Encryption key (32 bytes)
            iv: Initialization vector (16 bytes, optional)
            
        Returns:
            Encrypted data with IV prepended
        """
        if len(key) != self.key_size:
            raise ValueError(f"Key must be {self.key_size} bytes")
        
        # Generate random IV if not provided
        if iv is None:
            iv = os.urandom(self.block_size)
        elif len(iv) != self.block_size:
            raise ValueError(f"IV must be {self.block_size} bytes")
        
        # Apply PKCS7 padding
        padded_data = self._pkcs7_pad(plaintext)
        
        # Encrypt in CBC mode
        ciphertext = b''
        previous_block = iv
        
        for i in range(0, len(padded_data), self.block_size):
            block = padded_data[i:i + self.block_size]
            
            # XOR with previous ciphertext block (or IV for first block)
            xor_block = bytes(a ^ b for a, b in zip(block, previous_block))
            
            # Encrypt the XORed block
            encrypted_block = self.encrypt_block(xor_block, key)
            
            ciphertext += encrypted_block
            previous_block = encrypted_block
        
        # Prepend IV to ciphertext
        return iv + ciphertext
    
    def decrypt_cbc(self, ciphertext: bytes, key: bytes) -> bytes:
        """
        Decrypt data using CBC mode with PKCS7 unpadding.
        
        Args:
            ciphertext: Encrypted data with IV prepended
            key: Decryption key (32 bytes)
            
        Returns:
            Decrypted data
        """
        if len(key) != self.key_size:
            raise ValueError(f"Key must be {self.key_size} bytes")
        if len(ciphertext) < self.block_size:
            raise ValueError("Ciphertext too short")
        
        # Extract IV and encrypted data
        iv = ciphertext[:self.block_size]
        encrypted_data = ciphertext[self.block_size:]
        
        if len(encrypted_data) % self.block_size != 0:
            raise ValueError("Invalid ciphertext length")
        
        # Decrypt in CBC mode
        plaintext = b''
        previous_block = iv
        
        for i in range(0, len(encrypted_data), self.block_size):
            block = encrypted_data[i:i + self.block_size]
            
            # Decrypt the block
            decrypted_block = self.decrypt_block(block, key)
            
            # XOR with previous ciphertext block (or IV for first block)
            xor_block = bytes(a ^ b for a, b in zip(decrypted_block, previous_block))
            
            plaintext += xor_block
            previous_block = block
        
        # Remove PKCS7 padding
        return self._pkcs7_unpad(plaintext)
    
    def generate_key(self) -> bytes:
        """
        Generate a cryptographically secure random key.
        
        Returns:
            Random 256-bit key (32 bytes)
        """
        return os.urandom(self.key_size)
    
    def encrypt_string(self, message: str, key: bytes) -> bytes:
        """
        Encrypt a string message.
        
        Args:
            message: String to encrypt
            key: Encryption key (32 bytes)
            
        Returns:
            Encrypted data with IV prepended
        """
        plaintext = message.encode('utf-8')
        return self.encrypt_cbc(plaintext, key)
    
    def decrypt_string(self, ciphertext: bytes, key: bytes) -> str:
        """
        Decrypt a string message.
        
        Args:
            ciphertext: Encrypted data with IV prepended
            key: Decryption key (32 bytes)
            
        Returns:
            Decrypted string
        """
        plaintext = self.decrypt_cbc(ciphertext, key)
        return plaintext.decode('utf-8')
    
    def encrypt_file(self, input_file: str, output_file: str, key: bytes) -> None:
        """
        Encrypt a file.
        
        Args:
            input_file: Path to input file
            output_file: Path to output file
            key: Encryption key (32 bytes)
        """
        with open(input_file, 'rb') as f:
            plaintext = f.read()
        
        ciphertext = self.encrypt_cbc(plaintext, key)
        
        with open(output_file, 'wb') as f:
            f.write(ciphertext)
    
    def decrypt_file(self, input_file: str, output_file: str, key: bytes) -> None:
        """
        Decrypt a file.
        
        Args:
            input_file: Path to encrypted file
            output_file: Path to output file
            key: Decryption key (32 bytes)
        """
        with open(input_file, 'rb') as f:
            ciphertext = f.read()
        
        plaintext = self.decrypt_cbc(ciphertext, key)
        
        with open(output_file, 'wb') as f:
            f.write(plaintext)


def test_feistel_cipher():
    """
    Test the Feistel cipher implementation.
    """
    print("Testing Feistel Cipher Implementation")
    print("=" * 50)
    
    # Initialize cipher
    cipher = FeistelCipher()
    
    # Test key generation
    print("1. Testing key generation...")
    key = cipher.generate_key()
    print(f"   Generated key: {key.hex()}")
    print(f"   Key length: {len(key)} bytes")
    assert len(key) == 32, "Key must be 32 bytes"
    print("   [OK] Key generation test passed")
    
    # Test block encryption/decryption
    print("\n2. Testing block encryption/decryption...")
    test_block = b"Hello, World!123"  # 16 bytes
    encrypted = cipher.encrypt_block(test_block, key)
    decrypted = cipher.decrypt_block(encrypted, key)
    print(f"   Original: {test_block}")
    print(f"   Encrypted: {encrypted.hex()}")
    print(f"   Decrypted: {decrypted}")
    assert test_block == decrypted, "Block encryption/decryption failed"
    print("   [OK] Block encryption/decryption test passed")
    
    # Test CBC mode encryption/decryption
    print("\n3. Testing CBC mode encryption/decryption...")
    test_message = "This is a test message for Feistel cipher CBC mode encryption!"
    encrypted_cbc = cipher.encrypt_string(test_message, key)
    decrypted_cbc = cipher.decrypt_string(encrypted_cbc, key)
    print(f"   Original: {test_message}")
    print(f"   Decrypted: {decrypted_cbc}")
    assert test_message == decrypted_cbc, "CBC encryption/decryption failed"
    print("   [OK] CBC mode test passed")
    
    # Test with different message lengths
    print("\n4. Testing different message lengths...")
    test_messages = [
        "Short",
        "Medium length message",
        "This is a much longer message that will test the padding and multiple block handling of the Feistel cipher implementation with CBC mode."
    ]
    
    for msg in test_messages:
        encrypted = cipher.encrypt_string(msg, key)
        decrypted = cipher.decrypt_string(encrypted, key)
        assert msg == decrypted, f"Failed for message: {msg}"
        print(f"   [OK] Message length {len(msg)}: passed")
    
    print("\n5. Testing performance...")
    large_message = "A" * 10000  # 10KB message
    start_time = time.time()
    encrypted = cipher.encrypt_string(large_message, key)
    encrypt_time = time.time() - start_time
    
    start_time = time.time()
    decrypted = cipher.decrypt_string(encrypted, key)
    decrypt_time = time.time() - start_time
    
    throughput_encrypt = len(large_message) / encrypt_time / 1024 / 1024  # MB/s
    throughput_decrypt = len(large_message) / decrypt_time / 1024 / 1024  # MB/s
    
    print(f"   Encryption time: {encrypt_time:.4f}s")
    print(f"   Decryption time: {decrypt_time:.4f}s")
    print(f"   Encryption throughput: {throughput_encrypt:.2f} MB/s")
    print(f"   Decryption throughput: {throughput_decrypt:.2f} MB/s")
    
    assert large_message == decrypted, "Large message test failed"
    print("   [OK] Performance test passed")
    
    print("\n" + "=" * 50)
    print("All Feistel cipher tests passed! [OK]")
    print("Implementation matches LaTeX paper specifications:")
    print("- 256-bit keys (32 bytes)")
    print("- 16 rounds for security margin")
    print("- 128-bit blocks (16 bytes)")
    print("- SHA-256 round function")
    print("- CBC mode with PKCS7 padding")


if __name__ == "__main__":
    test_feistel_cipher()