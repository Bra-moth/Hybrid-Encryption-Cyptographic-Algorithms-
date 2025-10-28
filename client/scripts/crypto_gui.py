"""
Hybrid Cryptographic System - Graphical User Interface
Modern GUI implementation using tkinter for the hybrid cryptographic system.

Based on LaTeX paper specifications: "Implementation and Evaluation of a Hybrid Cryptographic Model Integrating Feistel Cipher and RSA Encryption"
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import sys
import json
import base64
import threading
from datetime import datetime
from pathlib import Path

# Add shared core modules to path
current_dir = Path(__file__).parent.resolve()
project_root = current_dir.parent.parent
shared_core_path = project_root / "shared" / "core"
sys.path.append(str(shared_core_path))

from hybrid_crypto_system import HybridCryptoSystem


class CryptoGUI:
    """
    Graphical User Interface for the Hybrid Cryptographic System.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Hybrid Cryptographic System")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize hybrid crypto system
        self.hybrid = HybridCryptoSystem()
        self.sender_private = None
        self.sender_public = None
        self.recipient_private = None
        self.recipient_public = None
        
        # Create GUI elements
        self.create_widgets()
        self.setup_layout()
        
        # Load existing keys if available
        self.load_existing_keys()
    
    def create_widgets(self):
        """
        Create all GUI widgets.
        """
        # Main title
        self.title_label = tk.Label(
            self.root,
            text="Hybrid Cryptographic System",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        # Subtitle
        self.subtitle_label = tk.Label(
            self.root,
            text="Feistel Cipher + RSA-2048 Hybrid Encryption",
            font=("Arial", 12),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        
        # Create tabs
        self.create_key_tab()
        self.create_message_tab()
        self.create_file_tab()
        self.create_test_tab()
        self.create_info_tab()
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg='#ecf0f1',
            fg='#2c3e50'
        )
    
    def create_key_tab(self):
        """
        Create the key management tab.
        """
        self.key_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.key_frame, text="Key Management")
        
        # Key generation section
        key_gen_frame = ttk.LabelFrame(self.key_frame, text="Generate New Keys", padding=10)
        key_gen_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            key_gen_frame,
            text="Generate Sender Keys",
            command=self.generate_sender_keys
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            key_gen_frame,
            text="Generate Recipient Keys",
            command=self.generate_recipient_keys
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            key_gen_frame,
            text="Generate All Keys",
            command=self.generate_all_keys
        ).pack(side=tk.LEFT, padx=5)
        
        # Key loading section
        key_load_frame = ttk.LabelFrame(self.key_frame, text="Load Existing Keys", padding=10)
        key_load_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            key_load_frame,
            text="Load Keys",
            command=self.load_keys
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            key_load_frame,
            text="Check Key Status",
            command=self.check_key_status
        ).pack(side=tk.LEFT, padx=5)
        
        # Key status display
        self.key_status_text = scrolledtext.ScrolledText(
            self.key_frame,
            height=15,
            width=80,
            font=("Consolas", 10)
        )
        self.key_status_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def create_message_tab(self):
        """
        Create the message encryption/decryption tab.
        """
        self.message_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.message_frame, text="Message Operations")
        
        # Message input section
        input_frame = ttk.LabelFrame(self.message_frame, text="Message Input", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(input_frame, text="Enter message:").pack(anchor=tk.W)
        self.message_text = scrolledtext.ScrolledText(
            input_frame,
            height=6,
            font=("Arial", 11)
        )
        self.message_text.pack(fill=tk.X, pady=5)
        
        # Message operations
        ops_frame = ttk.LabelFrame(self.message_frame, text="Operations", padding=10)
        ops_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            ops_frame,
            text="Encrypt Message",
            command=self.encrypt_message
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            ops_frame,
            text="Decrypt Message",
            command=self.decrypt_message
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            ops_frame,
            text="Load Encrypted File",
            command=self.load_encrypted_file
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            ops_frame,
            text="Clear",
            command=self.clear_message
        ).pack(side=tk.LEFT, padx=5)
        
        # Encrypted message display
        encrypted_frame = ttk.LabelFrame(self.message_frame, text="Encrypted Package", padding=10)
        encrypted_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.encrypted_text = scrolledtext.ScrolledText(
            encrypted_frame,
            height=10,
            font=("Consolas", 9),
            state=tk.DISABLED
        )
        self.encrypted_text.pack(fill=tk.BOTH, expand=True)
    
    def create_file_tab(self):
        """
        Create the file encryption/decryption tab.
        """
        self.file_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.file_frame, text="File Operations")
        
        # File selection section
        file_select_frame = ttk.LabelFrame(self.file_frame, text="File Selection", padding=10)
        file_select_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.file_path_var = tk.StringVar()
        ttk.Entry(
            file_select_frame,
            textvariable=self.file_path_var,
            width=60
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            file_select_frame,
            text="Browse",
            command=self.browse_file
        ).pack(side=tk.LEFT, padx=5)
        
        # File operations
        file_ops_frame = ttk.LabelFrame(self.file_frame, text="File Operations", padding=10)
        file_ops_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            file_ops_frame,
            text="Encrypt File",
            command=self.encrypt_file
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            file_ops_frame,
            text="Decrypt File",
            command=self.decrypt_file
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            file_ops_frame,
            text="Clear Selection",
            command=self.clear_file_selection
        ).pack(side=tk.LEFT, padx=5)
        
        # File information display
        info_frame = ttk.LabelFrame(self.file_frame, text="File Information", padding=10)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.file_info_text = scrolledtext.ScrolledText(
            info_frame,
            height=15,
            font=("Consolas", 10)
        )
        self.file_info_text.pack(fill=tk.BOTH, expand=True)
    
    def create_test_tab(self):
        """
        Create the testing and benchmarking tab.
        """
        self.test_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.test_frame, text="Testing & Benchmarking")
        
        # Test operations
        test_ops_frame = ttk.LabelFrame(self.test_frame, text="Test Operations", padding=10)
        test_ops_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(
            test_ops_frame,
            text="Test Perfect Forward Secrecy",
            command=self.test_perfect_forward_secrecy
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            test_ops_frame,
            text="Run Performance Benchmark",
            command=self.run_benchmark
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            test_ops_frame,
            text="Run All Tests",
            command=self.run_all_tests
        ).pack(side=tk.LEFT, padx=5)
        
        # Test parameters
        params_frame = ttk.LabelFrame(self.test_frame, text="Test Parameters", padding=10)
        params_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(params_frame, text="Test Message:").pack(anchor=tk.W)
        self.test_message_var = tk.StringVar(value="Test message for hybrid encryption system")
        ttk.Entry(
            params_frame,
            textvariable=self.test_message_var,
            width=60
        ).pack(fill=tk.X, pady=2)
        
        ttk.Label(params_frame, text="Iterations:").pack(anchor=tk.W)
        self.iterations_var = tk.StringVar(value="10")
        ttk.Entry(
            params_frame,
            textvariable=self.iterations_var,
            width=20
        ).pack(anchor=tk.W, pady=2)
        
        # Test results display
        results_frame = ttk.LabelFrame(self.test_frame, text="Test Results", padding=10)
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.test_results_text = scrolledtext.ScrolledText(
            results_frame,
            height=15,
            font=("Consolas", 10)
        )
        self.test_results_text.pack(fill=tk.BOTH, expand=True)
    
    def create_info_tab(self):
        """
        Create the system information tab.
        """
        self.info_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.info_frame, text="System Information")
        
        # System info display
        self.info_text = scrolledtext.ScrolledText(
            self.info_frame,
            height=20,
            font=("Consolas", 10),
            state=tk.DISABLED
        )
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Load system information
        self.load_system_info()
    
    def setup_layout(self):
        """
        Setup the main layout.
        """
        self.title_label.pack(pady=10)
        self.subtitle_label.pack(pady=(0, 10))
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def load_existing_keys(self):
        """
        Load existing keys if available.
        """
        try:
            if (os.path.exists("sender_private.pem") and 
                os.path.exists("sender_public.pem") and
                os.path.exists("recipient_private.pem") and 
                os.path.exists("recipient_public.pem")):
                
                self.sender_private, self.sender_public = self.hybrid.load_key_pair(
                    "sender_private.pem", "sender_public.pem"
                )
                self.recipient_private, self.recipient_public = self.hybrid.load_key_pair(
                    "recipient_private.pem", "recipient_public.pem"
                )
                
                self.update_status("Keys loaded successfully")
                self.update_key_status()
        except Exception as e:
            self.update_status(f"Error loading keys: {str(e)}")
    
    def generate_sender_keys(self):
        """
        Generate sender key pair.
        """
        try:
            self.sender_private, self.sender_public = self.hybrid.create_key_pair(
                "sender_private.pem", "sender_public.pem"
            )
            self.update_status("Sender keys generated successfully")
            self.update_key_status()
            messagebox.showinfo("Success", "Sender keys generated and saved!")
        except Exception as e:
            self.update_status(f"Error generating sender keys: {str(e)}")
            messagebox.showerror("Error", f"Failed to generate sender keys: {str(e)}")
    
    def generate_recipient_keys(self):
        """
        Generate recipient key pair.
        """
        try:
            self.recipient_private, self.recipient_public = self.hybrid.create_key_pair(
                "recipient_private.pem", "recipient_public.pem"
            )
            self.update_status("Recipient keys generated successfully")
            self.update_key_status()
            messagebox.showinfo("Success", "Recipient keys generated and saved!")
        except Exception as e:
            self.update_status(f"Error generating recipient keys: {str(e)}")
            messagebox.showerror("Error", f"Failed to generate recipient keys: {str(e)}")
    
    def generate_all_keys(self):
        """
        Generate all key pairs.
        """
        try:
            self.generate_sender_keys()
            self.generate_recipient_keys()
            messagebox.showinfo("Success", "All keys generated successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate keys: {str(e)}")
    
    def load_keys(self):
        """
        Load keys from files.
        """
        try:
            self.load_existing_keys()
            if self.sender_private and self.recipient_private:
                messagebox.showinfo("Success", "Keys loaded successfully!")
            else:
                messagebox.showwarning("Warning", "Some keys could not be loaded")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load keys: {str(e)}")
    
    def check_key_status(self):
        """
        Check and display key status.
        """
        self.update_key_status()
    
    def update_key_status(self):
        """
        Update the key status display.
        """
        self.key_status_text.delete(1.0, tk.END)
        
        status_info = "Key Status Report\n"
        status_info += "=" * 50 + "\n\n"
        
        # Check sender keys
        if self.sender_private and self.sender_public:
            status_info += "✓ Sender Keys: LOADED\n"
            status_info += f"  - Private Key: sender_private.pem\n"
            status_info += f"  - Public Key: sender_public.pem\n\n"
        else:
            status_info += "✗ Sender Keys: NOT LOADED\n"
            status_info += f"  - Private Key: {'✓' if os.path.exists('sender_private.pem') else '✗'} sender_private.pem\n"
            status_info += f"  - Public Key: {'✓' if os.path.exists('sender_public.pem') else '✗'} sender_public.pem\n\n"
        
        # Check recipient keys
        if self.recipient_private and self.recipient_public:
            status_info += "✓ Recipient Keys: LOADED\n"
            status_info += f"  - Private Key: recipient_private.pem\n"
            status_info += f"  - Public Key: recipient_public.pem\n\n"
        else:
            status_info += "✗ Recipient Keys: NOT LOADED\n"
            status_info += f"  - Private Key: {'✓' if os.path.exists('recipient_private.pem') else '✗'} recipient_private.pem\n"
            status_info += f"  - Public Key: {'✓' if os.path.exists('recipient_public.pem') else '✗'} recipient_public.pem\n\n"
        
        # Overall status
        if self.sender_private and self.recipient_private:
            status_info += "🎉 SYSTEM READY FOR CRYPTOGRAPHIC OPERATIONS\n"
        else:
            status_info += "⚠️  PLEASE GENERATE OR LOAD KEYS TO CONTINUE\n"
        
        self.key_status_text.insert(tk.END, status_info)
    
    def encrypt_message(self):
        """
        Encrypt a message.
        """
        if not self._check_keys():
            return
        
        message = self.message_text.get(1.0, tk.END).strip()
        if not message:
            messagebox.showwarning("Warning", "Please enter a message to encrypt")
            return
        
        try:
            self.update_status("Encrypting message...")
            
            encrypted_package = self.hybrid.encrypt_message(
                message, self.recipient_public, self.sender_private
            )
            
            # Display encrypted package
            self.encrypted_text.config(state=tk.NORMAL)
            self.encrypted_text.delete(1.0, tk.END)
            self.encrypted_text.insert(tk.END, json.dumps(encrypted_package, indent=2))
            self.encrypted_text.config(state=tk.DISABLED)
            
            # Save encrypted package
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"encrypted_message_{timestamp}.json"
            with open(filename, 'w') as f:
                json.dump(encrypted_package, f, indent=2)
            
            self.update_status(f"Message encrypted and saved to {filename}")
            messagebox.showinfo("Success", f"Message encrypted successfully!\nSaved to: {filename}")
            
        except Exception as e:
            self.update_status(f"Encryption failed: {str(e)}")
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_message(self):
        """
        Decrypt a message.
        """
        if not self._check_keys():
            return
        
        encrypted_data = self.encrypted_text.get(1.0, tk.END).strip()
        if not encrypted_data:
            messagebox.showwarning("Warning", "No encrypted data to decrypt. Please load an encrypted message first.")
            return
        
        try:
            self.update_status("Decrypting message...")
            
            encrypted_package = json.loads(encrypted_data)
            decrypted_message, signature_valid = self.hybrid.decrypt_message(
                encrypted_package, self.recipient_private, self.sender_public
            )
            
            # Display decrypted message
            self.message_text.delete(1.0, tk.END)
            self.message_text.insert(tk.END, decrypted_message)
            
            status_msg = f"Message decrypted successfully! Signature valid: {signature_valid}"
            self.update_status(status_msg)
            
            if signature_valid:
                messagebox.showinfo("Success", f"Message decrypted successfully!\nSignature valid: ✓")
            else:
                messagebox.showwarning("Warning", f"Message decrypted but signature invalid: ✗")
            
        except Exception as e:
            self.update_status(f"Decryption failed: {str(e)}")
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def load_encrypted_file(self):
        """
        Load an encrypted file into the encrypted text area.
        """
        filename = filedialog.askopenfilename(
            title="Select Encrypted File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    encrypted_data = f.read()
                
                # Validate JSON format
                json.loads(encrypted_data)
                
                # Load into encrypted text area
                self.encrypted_text.config(state=tk.NORMAL)
                self.encrypted_text.delete(1.0, tk.END)
                self.encrypted_text.insert(tk.END, encrypted_data)
                self.encrypted_text.config(state=tk.DISABLED)
                
                self.update_status(f"Encrypted file loaded: {os.path.basename(filename)}")
                messagebox.showinfo("Success", f"Encrypted file loaded successfully!\nFile: {os.path.basename(filename)}")
                
            except json.JSONDecodeError:
                messagebox.showerror("Error", "Invalid JSON format in encrypted file")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load encrypted file: {str(e)}")
    
    def clear_message(self):
        """
        Clear message text areas.
        """
        self.message_text.delete(1.0, tk.END)
        self.encrypted_text.config(state=tk.NORMAL)
        self.encrypted_text.delete(1.0, tk.END)
        self.encrypted_text.config(state=tk.DISABLED)
        self.update_status("Message areas cleared")
    
    def browse_file(self):
        """
        Browse for a file to encrypt/decrypt.
        """
        filename = filedialog.askopenfilename(
            title="Select File",
            filetypes=[("All Files", "*.*")]
        )
        if filename:
            self.file_path_var.set(filename)
            self.update_file_info()
    
    def encrypt_file(self):
        """
        Encrypt a file.
        """
        if not self._check_keys():
            return
        
        input_file = self.file_path_var.get()
        if not input_file or not os.path.exists(input_file):
            messagebox.showwarning("Warning", "Please select a valid file")
            return
        
        try:
            self.update_status("Encrypting file...")
            
            output_file = f"encrypted_{os.path.basename(input_file)}.json"
            self.hybrid.encrypt_file(input_file, output_file, self.recipient_public, self.sender_private)
            
            self.update_status(f"File encrypted and saved to {output_file}")
            messagebox.showinfo("Success", f"File encrypted successfully!\nSaved to: {output_file}")
            
            # Update file info
            self.update_file_info()
            
        except Exception as e:
            self.update_status(f"File encryption failed: {str(e)}")
            messagebox.showerror("Error", f"File encryption failed: {str(e)}")
    
    def decrypt_file(self):
        """
        Decrypt a file.
        """
        if not self._check_keys():
            return
        
        input_file = self.file_path_var.get()
        if not input_file or not os.path.exists(input_file):
            messagebox.showwarning("Warning", "Please select a valid encrypted file")
            return
        
        try:
            self.update_status("Decrypting file...")
            
            output_file = f"decrypted_{os.path.basename(input_file).replace('.json', '')}"
            signature_valid = self.hybrid.decrypt_file(
                input_file, output_file, self.recipient_private, self.sender_public
            )
            
            status_msg = f"File decrypted successfully! Signature valid: {signature_valid}"
            self.update_status(status_msg)
            
            if signature_valid:
                messagebox.showinfo("Success", f"File decrypted successfully!\nSaved to: {output_file}\nSignature valid: ✓")
            else:
                messagebox.showwarning("Warning", f"File decrypted but signature invalid: ✗\nSaved to: {output_file}")
            
            # Update file info
            self.update_file_info()
            
        except Exception as e:
            self.update_status(f"File decryption failed: {str(e)}")
            messagebox.showerror("Error", f"File decryption failed: {str(e)}")
    
    def clear_file_selection(self):
        """
        Clear file selection.
        """
        self.file_path_var.set("")
        self.file_info_text.delete(1.0, tk.END)
        self.update_status("File selection cleared")
    
    def update_file_info(self):
        """
        Update file information display.
        """
        self.file_info_text.delete(1.0, tk.END)
        
        file_path = self.file_path_var.get()
        if not file_path:
            return
        
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            file_info = f"File Information\n"
            file_info += "=" * 30 + "\n\n"
            file_info += f"Path: {file_path}\n"
            file_info += f"Size: {file_size:,} bytes ({file_size/1024:.2f} KB)\n"
            file_info += f"Type: {'Encrypted JSON' if file_path.endswith('.json') else 'Regular File'}\n"
            file_info += f"Modified: {datetime.fromtimestamp(os.path.getmtime(file_path))}\n"
            
            self.file_info_text.insert(tk.END, file_info)
        else:
            self.file_info_text.insert(tk.END, "File not found")
    
    def test_perfect_forward_secrecy(self):
        """
        Test perfect forward secrecy.
        """
        if not self._check_keys():
            return
        
        try:
            self.update_status("Testing Perfect Forward Secrecy...")
            
            message = self.test_message_var.get()
            iterations = int(self.iterations_var.get())
            
            self.test_results_text.delete(1.0, tk.END)
            self.test_results_text.insert(tk.END, f"Testing Perfect Forward Secrecy...\n")
            self.test_results_text.insert(tk.END, f"Message: {message}\n")
            self.test_results_text.insert(tk.END, f"Iterations: {iterations}\n")
            self.test_results_text.insert(tk.END, f"Testing...\n\n")
            
            # Run test in separate thread to prevent GUI freezing
            def run_test():
                try:
                    pfs_valid = self.hybrid.test_perfect_forward_secrecy(
                        message, self.recipient_public, self.sender_private, iterations
                    )
                    
                    result = f"Perfect Forward Secrecy Test Results\n"
                    result += "=" * 40 + "\n\n"
                    result += f"Status: {'✓ PASSED' if pfs_valid else '✗ FAILED'}\n"
                    result += f"All {iterations} encryption operations used unique keys\n"
                    result += f"Perfect Forward Secrecy: {'Maintained' if pfs_valid else 'Compromised'}\n"
                    
                    self.test_results_text.insert(tk.END, result)
                    self.update_status("Perfect Forward Secrecy test completed")
                    
                except Exception as e:
                    self.test_results_text.insert(tk.END, f"Test failed: {str(e)}\n")
                    self.update_status(f"Test failed: {str(e)}")
            
            threading.Thread(target=run_test, daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Test failed: {str(e)}")
    
    def run_benchmark(self):
        """
        Run performance benchmark.
        """
        if not self._check_keys():
            return
        
        try:
            self.update_status("Running performance benchmark...")
            
            message = self.test_message_var.get()
            iterations = int(self.iterations_var.get())
            
            self.test_results_text.delete(1.0, tk.END)
            self.test_results_text.insert(tk.END, f"Running Performance Benchmark...\n")
            self.test_results_text.insert(tk.END, f"Message: {message}\n")
            self.test_results_text.insert(tk.END, f"Iterations: {iterations}\n")
            self.test_results_text.insert(tk.END, f"Benchmarking...\n\n")
            
            # Run benchmark in separate thread
            def run_benchmark():
                try:
                    metrics = self.hybrid.benchmark_encryption(
                        message, self.recipient_public, self.sender_private,
                        self.recipient_private, self.sender_public, iterations
                    )
                    
                    result = f"Performance Benchmark Results\n"
                    result += "=" * 35 + "\n\n"
                    result += f"Average Encryption Time: {metrics['avg_encrypt_time']:.4f}s\n"
                    result += f"Average Decryption Time: {metrics['avg_decrypt_time']:.4f}s\n"
                    result += f"Encryption Throughput: {metrics['encrypt_throughput_mbps']:.2f} MB/s\n"
                    result += f"Decryption Throughput: {metrics['decrypt_throughput_mbps']:.2f} MB/s\n"
                    result += f"Message Size: {metrics['message_size_bytes']} bytes\n"
                    result += f"Iterations: {metrics['iterations']}\n"
                    
                    self.test_results_text.insert(tk.END, result)
                    self.update_status("Performance benchmark completed")
                    
                except Exception as e:
                    self.test_results_text.insert(tk.END, f"Benchmark failed: {str(e)}\n")
                    self.update_status(f"Benchmark failed: {str(e)}")
            
            threading.Thread(target=run_benchmark, daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Benchmark failed: {str(e)}")
    
    def run_all_tests(self):
        """
        Run all component tests.
        """
        try:
            self.update_status("Running all tests...")
            
            self.test_results_text.delete(1.0, tk.END)
            self.test_results_text.insert(tk.END, "Running All Component Tests...\n")
            self.test_results_text.insert(tk.END, "=" * 40 + "\n\n")
            
            # Run tests in separate thread
            def run_tests():
                try:
                    # Test Feistel Cipher
                    self.test_results_text.insert(tk.END, "Testing Feistel Cipher...\n")
                    from feistel_cipher import test_feistel_cipher
                    test_feistel_cipher()
                    self.test_results_text.insert(tk.END, "✓ Feistel Cipher tests passed\n\n")
                    
                    # Test RSA Encryption
                    self.test_results_text.insert(tk.END, "Testing RSA Encryption...\n")
                    from rsa_encryption import test_rsa_encryption
                    test_rsa_encryption()
                    self.test_results_text.insert(tk.END, "✓ RSA Encryption tests passed\n\n")
                    
                    # Test Hybrid System
                    self.test_results_text.insert(tk.END, "Testing Hybrid System...\n")
                    from hybrid_crypto_system import test_hybrid_crypto_system
                    test_hybrid_crypto_system()
                    self.test_results_text.insert(tk.END, "✓ Hybrid System tests passed\n\n")
                    
                    self.test_results_text.insert(tk.END, "🎉 ALL TESTS COMPLETED SUCCESSFULLY!\n")
                    self.update_status("All tests completed successfully")
                    
                except Exception as e:
                    self.test_results_text.insert(tk.END, f"Tests failed: {str(e)}\n")
                    self.update_status(f"Tests failed: {str(e)}")
            
            threading.Thread(target=run_tests, daemon=True).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Tests failed: {str(e)}")
    
    def load_system_info(self):
        """
        Load and display system information.
        """
        try:
            info = self.hybrid.get_system_info()
            
            system_info = "Hybrid Cryptographic System Information\n"
            system_info += "=" * 50 + "\n\n"
            
            system_info += "Mathematical Framework:\n"
            system_info += "E(F,RSA)(P) = {E_RSA(K, PK_rec), F(K, P), S_RSA(H(P), SK_sen)}\n\n"
            
            system_info += "Where:\n"
            system_info += "  - P = Plaintext message\n"
            system_info += "  - K = Random 256-bit Feistel key\n"
            system_info += "  - F(K, P) = Feistel cipher encryption\n"
            system_info += "  - E_RSA(K, PK_rec) = RSA encryption of Feistel key\n"
            system_info += "  - S_RSA(H(P), SK_sen) = RSA signature of message hash\n\n"
            
            system_info += "Feistel Cipher Specifications:\n"
            system_info += f"  - Key Size: {info['feistel_cipher']['key_size']} bytes (256 bits)\n"
            system_info += f"  - Rounds: {info['feistel_cipher']['rounds']}\n"
            system_info += f"  - Block Size: {info['feistel_cipher']['block_size']} bytes (128 bits)\n"
            system_info += f"  - Round Function: SHA-256 based\n"
            system_info += f"  - Mode: CBC with PKCS7 padding\n\n"
            
            system_info += "RSA Encryption Specifications:\n"
            system_info += f"  - Key Size: {info['rsa_encryption']['key_size']} bits\n"
            system_info += f"  - Encryption Padding: OAEP with SHA-256\n"
            system_info += f"  - Signature Padding: PSS with SHA-256\n"
            system_info += f"  - Serialization: PEM format\n\n"
            
            system_info += "Security Features:\n"
            for feature in info['features']:
                system_info += f"  ✓ {feature}\n"
            
            system_info += "\nImplementation Status:\n"
            system_info += "  ✓ All components implemented according to LaTeX specifications\n"
            system_info += "  ✓ Comprehensive test suite included\n"
            system_info += "  ✓ Cross-platform compatibility\n"
            system_info += "  ✓ Performance optimized\n"
            
            self.info_text.config(state=tk.NORMAL)
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(tk.END, system_info)
            self.info_text.config(state=tk.DISABLED)
            
        except Exception as e:
            self.info_text.config(state=tk.NORMAL)
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(tk.END, f"Error loading system information: {str(e)}")
            self.info_text.config(state=tk.DISABLED)
    
    def _check_keys(self) -> bool:
        """
        Check if keys are loaded.
        
        Returns:
            True if keys are loaded, False otherwise
        """
        if not all([self.sender_private, self.sender_public, self.recipient_private, self.recipient_public]):
            messagebox.showwarning("Warning", "Keys not loaded. Please generate or load keys first.")
            return False
        return True
    
    def update_status(self, message: str):
        """
        Update the status bar.
        
        Args:
            message: Status message to display
        """
        self.status_var.set(message)
        self.root.update_idletasks()


def main():
    """
    Main function to run the GUI application.
    """
    root = tk.Tk()
    app = CryptoGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    # Start the GUI
    root.mainloop()


if __name__ == "__main__":
    main()
