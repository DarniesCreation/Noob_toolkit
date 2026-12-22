import hashlib
import os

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
    
    for root, _, files in os.walk("."):

        for file in files:
            full_path = os.path.join(root, file)

            try:
                SHA_of_file = create_SHA_of_file(full_path)
                with open("SHA_of_files.txt", "a", encoding="utf-8") as f:
                    f.write(SHA_of_file)
                    f.write("\n")
            except FileNotFoundError:
                print("File not found")
            except PermissionError:
                print("You dont have permission")
                print("Permission error on file: ", file)

 
file_search_and_SHA = file_search()