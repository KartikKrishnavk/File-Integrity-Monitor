import os
import hashlib
import json

MONITOR_DIR = "monitor_folder"
BASELINE_FILE = "baseline.json"

def get_file_hash(path):
    """Generate SHA256 hash for a file"""
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except:
        return None

def create_baseline():
    """Create a baseline hash record of all files"""
    hashes = {}
    for root, _, files in os.walk(MONITOR_DIR):
        for file in files:
            full_path = os.path.join(root, file)
            hashes[full_path] = get_file_hash(full_path)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=4)
    print(f"[+] Baseline created for {len(hashes)} files.")

def check_integrity():
    """Check for file changes compared to the baseline"""
    if not os.path.exists(BASELINE_FILE):
        print("[!] No baseline found. Run option 1 first.")
        return

    with open(BASELINE_FILE, "r") as f:
        old_hashes = json.load(f)

    new_hashes = {}
    for root, _, files in os.walk(MONITOR_DIR):
        for file in files:
            full_path = os.path.join(root, file)
            new_hashes[full_path] = get_file_hash(full_path)

    added = [f for f in new_hashes if f not in old_hashes]
    deleted = [f for f in old_hashes if f not in new_hashes]
    modified = [f for f in new_hashes if f in old_hashes and new_hashes[f] != old_hashes[f]]

    print("\n=== Integrity Report ===")
    if not added and not deleted and not modified:
        print(" No changes detected.")
    else:
        if added:
            print("\n[+] New Files:")
            for f in added: print(" ", f)
        if deleted:
            print("\n[-] Deleted Files:")
            for f in deleted: print(" ", f)
        if modified:
            print("\n[!] Modified Files:")
            for f in modified: print(" ", f)
    print("========================\n")

if __name__ == "__main__":
    if not os.path.exists(MONITOR_DIR):
        os.mkdir(MONITOR_DIR)
        print(f"[+] Created folder '{MONITOR_DIR}'. Add files to monitor.\n")

    print("File Integrity Monitor")
    print("======================")
    print("1. Create Baseline")
    print("2. Check Integrity")

    option = input("Enter choice (1/2): ")
    if option == "1":
        create_baseline()
    elif option == "2":
        check_integrity()
    else:
        print("Invalid choice.")
