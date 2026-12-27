import psutil
import os
import time

def cpu_ram_disk_usage():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return cpu, ram, disk

def top_5_processes():
    procs = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        procs.append(proc.info)

    top_5 = sorted(procs, key=lambda p: p['memory_percent'] or 0)[-5:][::-1]

    return top_5
    

def main():
    try:
        while True:
            cpu, ram, disk = cpu_ram_disk_usage()
            print("CPU usage percent: ", cpu)
            print("RAM usage in GB: ", round(ram.used / (1024**3), 2))
            print("Free space on disk in GB", round(disk.free / (1024**3), 2), "\n")
            
            a = top_5_processes()
            for i in a:
                print("PID:", i["pid"], "|", "Name:", i["name"], "|", "MEM:", round(i["memory_percent"], 2))

            time.sleep(2)
            os.system("clear")
    except KeyboardInterrupt:
        print("\nMonitoring stopped")
        
if __name__ == "__main__":
    main()