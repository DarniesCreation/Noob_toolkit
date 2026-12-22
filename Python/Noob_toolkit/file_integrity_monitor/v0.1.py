import hashlib
import os


file = input("Enter file name: ")

def create_SHA_of_file(file):
    with open(file, "rb") as f:
        file_hash = hashlib.sha256()

        while True:
            chunk = f.read(4096)

            if not chunk:
                break
            else:
                file_hash.update(chunk)

        return file_hash.hexdigest()

def file_search():
    work_dir = os.getcwd()

    if work_dir != "/home/darni/31337code/Python/Noob_toolkit/file_integrity_monitor":
        os.chdir("/home/darni/31337code/Python/Noob_toolkit/file_integrity_monitor")
    
    for root, dirs, files in os.walk("."):
        print(root)
        print(dirs)

        for file in files:
            print(file)


try:
    hash_of_file = create_SHA_of_file(file)
    print(hash_of_file)
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("You dont have permission")


file_search()
