import psutil
import os
import time

def cpu_ram_disk_usage():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return cpu, ram, disk

def procces():
    procceses = psutil.process_iter(['pid', 'name', 'memory_percent'])
    print(procceses)

def main():
    try:
        while True:
            procces()
            cpu, ram, disk = cpu_ram_disk_usage()
            print("CPU usage percent: ", cpu)
            print("RAM usage in GB: ", round(ram.used / (1024**3), 2))
            print("Free space on disk in GB", round(disk.free / (1024**3), 2))
            time.sleep(2)
            os.system("clear")
    except KeyboardInterrupt:
        print("\nMonitoring stopped")
        
if __name__ == "__main__":
    main()