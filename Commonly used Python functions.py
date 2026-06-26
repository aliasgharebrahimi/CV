# Description: Copy this code, run it like this, it will show you the entire system information, from storage space to basic information, network, etc. If you have any questions, let me know, I will answer you as soon as possible.
# Please comment or tag me. Thank you.

# import 
import platform
import psutil
import socket

def get_system_specs():
    print("="*20, "System Information", "="*20)
    
    # 1. Basic system information
    print(f"System: {platform.system()}")
    print(f"Node Name: {platform.node()}")
    print(f"Release: {platform.release()}")
    print(f"Version: {platform.version()}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {platform.processor()}")

    print("\n" + "="*20, "CPU Info", "="*20)
    # 2. cpu information
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    # cpu usage percentage
    print(f"Current CPU Usage: {psutil.cpu_percent(interval=1)}%")

    print("\n" + "="*20, "Memory Info", "="*20)
    # 3. RAM information
    svmem = psutil.virtual_memory()
    # Convert to bytes
    print(f"Total: {svmem.total / (1024**3):.2f} GB")
    print(f"Available: {svmem.available / (1024**3):.2f} GB")
    print(f"Used: {svmem.used / (1024**3):.2f} GB")
    print(f"Percentage: {svmem.percent}%")

    print("\n" + "="*20, "Disk Info", "="*20)
    # 4. Storage memory information
    partition = psutil.disk_usage('/')
    print(f"Total: {partition.total / (1024**3):.2f} GB")
    print(f"Used: {partition.used / (1024**3):.2f} GB")
    print(f"Free: {partition.free / (1024**3):.2f} GB")
    print(f"Percentage: {partition.percent}%")

    print("\n" + "="*20, "Network Info", "="*20)
    # 5. Network information
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    print(f"Hostname: {hostname}")
    print(f"IP Address: {ip_address}")

if __name__ == "__main__":
    get_system_specs()