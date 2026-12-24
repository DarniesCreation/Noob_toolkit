import psutil

def procceses():
    i = 0
    
    for procces in psutil.process_iter(['pid', 'name', 'memory_percent']):
        i += 1
        if i == 5:
            break
        else:
            print(procces.info)


procceses()