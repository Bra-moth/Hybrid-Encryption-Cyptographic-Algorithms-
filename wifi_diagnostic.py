#!/usr/bin/env python3
"""
Wi-Fi Connection Diagnostic Tool
Helps troubleshoot client-server connection issues
"""

import socket
import requests
import subprocess
import sys
import time
import threading
from datetime import datetime

def get_local_ip():
    """Get local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "127.0.0.1"

def check_port_open(host, port, timeout=3):
    """Check if a port is open"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

def test_server_connection(host="127.0.0.1", port=8080):
    """Test server connection"""
    print(f"[TEST] Testing server connection to {host}:{port}")
    
    # Test 1: Port check
    print(f"1. Checking if port {port} is open...")
    if check_port_open(host, port):
        print(f"   [OK] Port {port} is open")
    else:
        print(f"   [FAIL] Port {port} is closed or filtered")
        return False
    
    # Test 2: HTTP request
    print(f"2. Testing HTTP connection...")
    try:
        url = f"http://{host}:{port}/api/status"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"   [OK] Server responding: {data.get('server', 'Unknown')}")
            print(f"   [INFO] Status: {data.get('status', 'Unknown')}")
            print(f"   [INFO] Crypto: {'Enabled' if data.get('crypto_enabled') else 'Disabled'}")
            return True
        else:
            print(f"   [FAIL] Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"   [FAIL] Connection refused - server not running")
        return False
    except requests.exceptions.Timeout:
        print(f"   [FAIL] Connection timeout")
        return False
    except Exception as e:
        print(f"   [FAIL] Error: {e}")
        return False

def scan_network_for_servers(port=8080):
    """Scan network for servers"""
    print(f"[SCAN] Scanning network for servers on port {port}...")
    
    local_ip = get_local_ip()
    ip_parts = local_ip.split('.')
    network_prefix = '.'.join(ip_parts[:-1])
    
    print(f"   Network range: {network_prefix}.x")
    
    servers_found = []
    
    def check_host(host):
        try:
            url = f"http://{host}:{port}/api/status"
            response = requests.get(url, timeout=1)
            if response.status_code == 200:
                data = response.json()
                servers_found.append({
                    'host': host,
                    'name': data.get('server', 'Unknown'),
                    'status': data.get('status', 'Unknown')
                })
                print(f"   [FOUND] Server: {host} - {data.get('server', 'Unknown')}")
        except:
            pass
    
    # Check common IPs
    threads = []
    for i in range(1, 255):
        host = f"{network_prefix}.{i}"
        thread = threading.Thread(target=check_host, args=(host,))
        thread.start()
        threads.append(thread)
        
        # Limit concurrent threads
        if len(threads) >= 50:
            for t in threads:
                t.join()
            threads = []
    
    # Wait for remaining threads
    for thread in threads:
        thread.join()
    
    print(f"   [RESULT] Found {len(servers_found)} server(s)")
    return servers_found

def check_firewall_and_network():
    """Check firewall and network settings"""
    print("[NETWORK] Checking firewall and network settings...")
    
    # Check if we can reach external sites
    try:
        response = requests.get("http://www.google.com", timeout=5)
        print("   [OK] Internet connection working")
    except:
        print("   [FAIL] Internet connection issues")
    
    # Check local network
    local_ip = get_local_ip()
    print(f"   [INFO] Local IP: {local_ip}")
    
    # Check common ports
    common_ports = [80, 443, 8080, 3000, 5000]
    print("   [CHECK] Checking common ports...")
    for port in common_ports:
        if check_port_open("127.0.0.1", port):
            print(f"      Port {port}: Open")
        else:
            print(f"      Port {port}: Closed")

def start_server_test():
    """Test starting a server"""
    print("[SERVER] Testing server startup...")
    
    try:
        # Try to start server
        print("   Starting server process...")
        process = subprocess.Popen([sys.executable, 'wifi_server.py', '--port', '8080'], 
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait for startup
        time.sleep(3)
        
        # Check if process is still running
        if process.poll() is None:
            print("   [OK] Server process started")
            
            # Test connection
            if test_server_connection():
                print("   [OK] Server is responding")
                process.terminate()
                return True
            else:
                print("   [FAIL] Server started but not responding")
                process.terminate()
                return False
        else:
            stdout, stderr = process.communicate()
            print(f"   [FAIL] Server process failed")
            print(f"   Error: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"   [FAIL] Error starting server: {e}")
        return False

def main():
    """Main diagnostic function"""
    print("[DIAGNOSTIC] WI-FI CONNECTION DIAGNOSTIC TOOL")
    print("=" * 50)
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Test 1: Check if server is already running
    print("TEST 1: Check existing server")
    print("-" * 30)
    if test_server_connection():
        print("[SUCCESS] Server is already running!")
    else:
        print("[FAIL] No server found")
    
    print()
    
    # Test 2: Network scan
    print("TEST 2: Network scan")
    print("-" * 30)
    servers = scan_network_for_servers()
    
    print()
    
    # Test 3: Firewall and network
    print("TEST 3: Network and firewall check")
    print("-" * 30)
    check_firewall_and_network()
    
    print()
    
    # Test 4: Try starting server
    print("TEST 4: Server startup test")
    print("-" * 30)
    start_server_test()
    
    print()
    print("[COMPLETE] DIAGNOSTIC COMPLETE")
    print("=" * 50)
    
    # Recommendations
    print("\n[RECOMMENDATIONS]:")
    if not servers:
        print("1. Start server first: python wifi_server.py")
        print("2. Check firewall settings")
        print("3. Ensure both devices are on same Wi-Fi network")
        print("4. Try different port: python wifi_server.py --port 9090")
    else:
        print("1. Servers found - client should be able to connect")
        print("2. Check client network scanning settings")
        print("3. Verify client is using correct port")

if __name__ == "__main__":
    main()