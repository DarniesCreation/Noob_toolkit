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

def save_hashes(hashes_dict):

    try:
        with open("baseline.json", "w", encoding='utf-8') as f:
            json.dump(hashes_dict, f, indent=4)
    except FileNotFoundError:
        print("File not found")
    except PermissionError:
        print("You dont have permission")
        
def compare_of_SHA(old_hashes, new_hashes):
    CHANGED = set()
    DELETED = set()
    NEW = set()

    for key in new_hashes:
        if key in old_hashes and new_hashes[key] != old_hashes[key]:
            CHANGED.add(key)

        if key not in old_hashes:
            NEW.add(key)
    for key in old_hashes:
        if key in old_hashes and key not in new_hashes:
            DELETED.add(key)

    return CHANGED, NEW, DELETED

def load_hashes():
    try:
        with open("baseline.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def main():

    new_hashes = file_search(IGNORED)
    old_hashes = load_hashes()
    if old_hashes == None:
        save_hashes(new_hashes)
    else:
        changed, new, deleted = compare_of_SHA(old_hashes, new_hashes)
        print('changed: ', changed)
        print('NEW: ', new)
        print("DELETE: ", deleted)

if __name__ == "__main__":
    main()

#ELI5 mf