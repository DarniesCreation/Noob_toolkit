import hashlib
import os
import json

IGNORED = {"baseline.json"}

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

def file_search(IGNORED):

    hashes = {

    }
        
    os.chdir("/home/darni/31337code/Python/Noob_toolkit/file_integrity_monitor")
    
    for root, _, files in os.walk("."):

        for file in files:
            if file in IGNORED:
                continue
            full_path = os.path.join(root, file)

            try:
                SHA_of_file = create_SHA_of_file(full_path)
                hashes[full_path] = SHA_of_file
            except FileNotFoundError:
                print("File not found")
            except PermissionError:
                print("You dont have permission")
                print("Permission error on file: ", file)

    return hashes

file_SHA = file_search(IGNORED)

def save_baseline(hashes_dict):

    try:
        with open("baseline.json", "w", encoding='utf-8') as f:
            json.dump(hashes_dict, f, indent=4)
    except FileNotFoundError:
        print("File not found")
    except PermissionError:
        print("You dont have permission")
        

save_baseline(file_SHA)

def compare_of_SHA(old_hashes):
    new_hashes = file_search()
    CHANGED = set()
    DELETED = set()
    NEW = set()

    for key in new_hashes:
        if key in old_hashes and new_hashes[key] != old_hashes[key]:
            CHANGED.add(key)

        if key not in old_hashes:
            NEW.add(key)
