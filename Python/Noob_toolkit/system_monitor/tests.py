import psutil

def top_5_processes():
    procs = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        procs.append(proc.info)

    top_5 = sorted(procs, key=lambda p: p['memory_percent'] or 0)[-5:][::-1]

    return top_5

a = top_5_processes()
for i in a:
    print("PID:", i["pid"], "|", "Name:", i["name"], "|", "MEM:", round(i["memory_percent"], 2))
