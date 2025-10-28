# Hybrid Cryptographic System Implementation

A comprehensive implementation of a hybrid cryptographic system that combines the efficiency of a custom Feistel cipher with the security of RSA-2048 asymmetric encryption, as described in the academic paper "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption."

## Project Structure

```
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
│   │   ├── decrypt_diagnostic.py   # Decryption diagnostic tool
│   │   └── client_server_demo.py   # Communication demo
│   └── tests/                       # Test modules
│
├── docs/                            # Documentation
│   ├── hybrid_crypto_paper.pdf     # Research paper
│   ├── hybrid_crypto_paper.tex     # LaTeX source
│   └── NCOS-NDSC*.pdf              # Assignment documents
│
├── main_launcher.py                # Main project launcher
└── requirements.txt                 # Python dependencies
```

## Features

### 🔐 **Hybrid Encryption Architecture**
- **Feistel Cipher**: Custom implementation with SHA-256 round function
- **RSA-2048**: OAEP padding for encryption, PSS padding for signatures
- **Perfect Forward Secrecy**: Unique keys for each encryption operation
- **Message Integrity**: SHA-256 hashing and digital signatures

### 🚀 **Performance Optimized**
- **High Throughput**: ~0.1-0.3 MB/s encryption performance
- **Efficient Memory Usage**: Optimized for large data processing
- **Scalable Design**: Linear performance scaling with data size

### 🛡️ **Security Features**
- **Sender Authentication**: RSA digital signatures
- **Message Integrity**: Cryptographic hash verification
- **Key Security**: RSA-2048 encrypted Feistel keys
- **Forward Secrecy**: Random key generation per message

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Core Dependencies
- `cryptography` - RSA encryption and digital signatures
- `psutil` - Performance monitoring
- `matplotlib` - Performance visualization
- `numpy` - Numerical computations

## Quick Start

### 1. Main Project Launcher
```bash
python main_launcher.py
```

### 2. Client-Server Communication Demo
```bash
python shared/utils/client_server_demo.py
```

### 3. Individual Components

#### Client Operations
```bash
# Run client component
python client/client_main.py

# Launch GUI
python client/scripts/launch_gui.py
```

#### Server Operations
```bash
# Run server component
python server/server_main.py
```

#### Core System Testing
```bash
# Test individual components
python shared/core/feistel_cipher.py
python shared/core/rsa_encryption.py
python shared/core/hybrid_crypto_system.py
```

### 4. Basic Usage (Programmatic)
```python
from shared.core.hybrid_crypto_system import HybridCryptoSystem

# Initialize the system
hybrid = HybridCryptoSystem()

# Generate key pairs
sender_private, sender_public = hybrid.create_key_pair(
    "sender_private.pem", "sender_public.pem"
)
recipient_private, recipient_public = hybrid.create_key_pair(
    "recipient_private.pem", "recipient_public.pem"
)

# Encrypt a message
message = "Hello, World!"
encrypted_package = hybrid.encrypt_message(
    message, recipient_public, sender_private
)

# Decrypt the message
decrypted_message, signature_valid = hybrid.decrypt_message(
    encrypted_package, recipient_private, sender_public
)

print(f"Decrypted: {decrypted_message}")
print(f"Signature valid: {signature_valid}")
```

## Architecture Overview

### Mathematical Framework

The hybrid system implements the following encryption process:

```
E(F,RSA)(P) = {E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}
```

Where:
- `P` = Plaintext message
- `K` = Random 256-bit Feistel key
- `F(K, P)` = Feistel cipher encryption
- `E_RSA(K, PK_rec)` = RSA encryption of Feistel key
- `S_RSA(H(P), SK_sen)` = RSA signature of message hash

### Workflow

1. **Key Generation**: Generate random 256-bit Feistel key
2. **Data Encryption**: Encrypt message with Feistel cipher (16 rounds)
3. **Key Encryption**: Encrypt Feistel key with RSA-2048
4. **Digital Signature**: Sign message hash with RSA-2048
5. **Packaging**: Combine all components

## Components

### 1. Core Cryptographic Modules (`shared/core/`)

#### Feistel Cipher (`feistel_cipher.py`)
- **Key Size**: 256 bits
- **Rounds**: 16 (security margin of 2.3x)
- **Block Size**: 128 bits
- **Round Function**: SHA-256 based
- **Modes**: CBC mode with PKCS7 padding

#### RSA Implementation (`rsa_encryption.py`)
- **Key Size**: 2048 bits
- **Encryption**: OAEP padding with SHA-256
- **Signatures**: PSS padding with SHA-256
- **Key Management**: PEM serialization with optional password protection

#### Hybrid System (`hybrid_crypto_system.py`)
- **Integration**: Combines Feistel and RSA components
- **Perfect Forward Secrecy**: Random keys per message
- **Comprehensive Error Handling**: Robust operation
- **Performance Monitoring**: Built-in timing and memory measurement

### 2. Client Components (`client/`)

#### Client Main (`client_main.py`)
- **Key Management**: Client-side key generation and loading
- **Message Operations**: Encrypt/decrypt messages for server communication
- **File Management**: Organized storage of keys and encrypted messages

#### GUI Interface (`scripts/crypto_gui.py`)
- **Modern GUI**: Built with tkinter for cross-platform compatibility
- **Tabbed Interface**: Organized into Key Management, Message Operations, File Operations, Testing, and System Information
- **Visual Feedback**: Real-time status updates and progress indicators
- **File Browser**: Easy file selection for encryption/decryption
- **Threaded Operations**: Non-blocking operations for better user experience

### 3. Server Components (`server/`)

#### Server Main (`server_main.py`)
- **Key Management**: Server-side key generation and loading
- **Message Operations**: Encrypt/decrypt messages for client communication
- **File Management**: Organized storage of keys and encrypted messages
- **Multi-client Support**: Handle multiple client connections

### 4. Utility Tools (`shared/utils/`)

#### System Launcher (`launcher.py`)
- **Unified Interface**: Single entry point for all functionality
- **Dependency Checking**: Automatic verification of requirements
- **Cross-platform**: Works on Windows, macOS, Linux

#### Decryption Diagnostic (`decrypt_diagnostic.py`)
- **Automated Diagnosis**: Identifies key file availability and encrypted message compatibility
- **Error Analysis**: Explains specific decryption failure causes
- **Auto-Fix**: Generates missing keys automatically
- **Test Creation**: Creates fresh encrypted messages for verification

#### Communication Demo (`client_server_demo.py`)
- **End-to-End Demo**: Complete client-server communication example
- **Key Exchange**: Demonstrates secure key sharing
- **Message Flow**: Shows encrypted message exchange
- **Verification**: Validates digital signatures and message integrity

## Evaluation Results

### Performance Comparison
Based on comprehensive testing across different data sizes:

| Data Size | Feistel Cipher | RSA-2048 | Hybrid System | Analysis |
|-----------|----------------|----------|---------------|----------|
| 1 KB      | 0.30 MB/s      | 2.1 KB/s | 0.11 MB/s     | Hybrid provides security + performance |
| 10 KB     | 0.31 MB/s      | 2.1 KB/s | 0.11 MB/s     | Consistent performance |
| 100 KB    | 0.30 MB/s      | N/A      | 0.11 MB/s     | Hybrid handles large data |

### Security Features Comparison

| Feature                 | Feistel Only | RSA Only | Hybrid | Winner |
|-------------------------|--------------|----------|--------|--------|
| Data Encryption         | ✓            | ✓        | ✓      | All |
| Key Exchange Security   | ✗            | ✓        | ✓      | RSA/Hybrid |
| Sender Authentication   | ✗            | ✓        | ✓      | RSA/Hybrid |
| Message Integrity       | ✗            | ✓        | ✓      | RSA/Hybrid |
| Perfect Forward Secrecy | ✗            | ✗        | ✓      | **Hybrid Only** |
| Large Data Handling     | ✓            | ✗        | ✓      | Feistel/Hybrid |
| Tampering Detection     | ✗            | ✓        | ✓      | RSA/Hybrid |

### Key Security Test Results
- **Perfect Forward Secrecy**: ✅ PASSED (5/5 unique keys generated)
- **Message Integrity**: ✅ PASSED (tampering detection working)
- **Sender Authentication**: ✅ PASSED (digital signatures verified)
- **Key Interception Resistance**: ✅ PASSED (RSA-2048 encrypted keys)

## Security Analysis

### Resistance to Attacks
- **Key Interception**: RSA-2048 encrypted Feistel keys
- **Message Integrity**: SHA-256 hashes and RSA signatures
- **Forward Secrecy**: Unique keys prevent historical compromise
- **Known-Plaintext**: Random keys provide statistical independence

### Cryptographic Strength
- **Feistel Cipher**: 256-bit key space (2^256 possibilities)
- **RSA Encryption**: 2048-bit security
- **Digital Signatures**: RSA-PSS with SHA-256
- **Hash Function**: SHA-256 for integrity verification

## Real-World Applications

### Secure Communication
- **Email Encryption**: End-to-end secure messaging
- **File Sharing**: Secure file transfer with integrity verification
- **Document Management**: Secure storage and transmission

### Enterprise Solutions
- **API Security**: Microservice communication protection
- **Database Encryption**: Data at rest and in transit
- **Backup Systems**: Secure data archival

### Research and Education
- **Cryptographic Research**: Implementation of hybrid systems
- **Academic Projects**: Demonstration of security principles
- **Performance Analysis**: Benchmarking cryptographic algorithms

## Testing

### Run All Tests
```bash
# Test individual components
python shared/core/feistel_cipher.py
python shared/core/rsa_encryption.py
python shared/core/hybrid_crypto_system.py

# Run communication demo
python shared/utils/client_server_demo.py

# Launch main project
python main_launcher.py
```

### Test Coverage
- ✅ Unit tests for all components
- ✅ Integration tests for hybrid system
- ✅ Performance benchmarking
- ✅ Security validation
- ✅ Error handling verification
- ✅ Client-server communication tests

## API Reference

### HybridCryptoSystem Class

#### Methods
- `encrypt_message(message, recipient_public_key, sender_private_key)` - Encrypt a message
- `decrypt_message(encrypted_package, recipient_private_key, sender_public_key)` - Decrypt a message
- `encrypt_file(input_file, output_file, recipient_public_key, sender_private_key)` - Encrypt a file
- `decrypt_file(input_file, output_file, recipient_private_key, sender_public_key)` - Decrypt a file
- `create_key_pair(private_file, public_file, password=None)` - Generate RSA key pair
- `load_key_pair(private_file, public_file, password=None)` - Load RSA key pair
- `benchmark_encryption(message, recipient_public_key, sender_private_key, recipient_private_key, sender_public_key, iterations=100)` - Performance testing

## Contributing

### Development Setup
```bash
# Clone repository
git clone <repository-url>
cd hybrid-crypto-system

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest shared/tests/

# Code formatting
black *.py
flake8 *.py
```

### Code Style
- Follow PEP 8 guidelines
- Use type hints for function parameters
- Include comprehensive docstrings
- Write unit tests for new features

## License

This implementation is provided for educational and research purposes. Please ensure compliance with local regulations regarding cryptographic software.

## References

1. Feistel, H. (1973). Cryptography and Computer Privacy. *Scientific American*, 228, 15-23.
2. Rivest, R.L., Shamir, A., & Adleman, L. (1978). A method for obtaining digital signatures and public-key cryptosystems. *Communications of the ACM*, 21, 120-126.
3. Schneier, B. (1996). *Applied Cryptography: Protocols, Algorithms and Source Code in C*. John Wiley & Sons.
4. Stallings, W. (2017). *Cryptography and Network Security: Principles and Practice*. Pearson.
5. Menezes, A.J., Van Oorschot, P.C., & Vanstone, S.A. (2018). *Handbook of Applied Cryptography*. CRC Press.

## Support

For questions, issues, or contributions, please refer to the project documentation or contact the development team.

---

**Note**: This implementation is for educational and research purposes. For production use, consider additional security audits and compliance requirements.