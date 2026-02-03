import socket

def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")
        s.close()
    except KeyboardInterrupt:
        print("\n[-] Scan cancelled by user.")
        exit()
    except socket.gaierror:
        print("[-] Invalid hostname or IP address.")
        exit()
    except socket.error:
        print("[-] Couldn't connect to server.")
        exit()

print("===== Simple Python Port Scanner =====")

# User input
target = input("Enter target IP or domain: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

for port in range(start_port, end_port + 1):
    scan_port(target, port)

print("\nScan complete!")
