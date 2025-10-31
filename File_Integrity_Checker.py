import sys
import hashlib
import os

def get_file_hash(filepath):
    """
    Calculates the SHA-256 hash of a file.
    Args:
        filepath (str): The path to the file.
    Returns:
        str: The calculated SHA-256 hash as a hexadecimal string, or None on error.
    """
    try:
        # Create a SHA-256 hash object
        hasher = hashlib.sha256() 
        # Read the file in chunks to handle large files efficiently
        with open(filepath, 'rb') as f:
            while chunk := f.read(8192):  # Read in 8KB chunks
                hasher.update(chunk)
        # Return the hexadecimal digest
        return hasher.hexdigest()
        
    except FileNotFoundError:
        print(f"Error: File not found at '{filepath}'")
        return None
    except PermissionError:
        print(f"Error: Permission denied. Cannot read file '{filepath}'")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None
    
def check_integrity(filepath, expected_hash):
    """
    Compares a file's current SHA-256 hash against an expected hash.
    """
    print(f"[*] Calculating current hash for: {filepath}...")
    # Call the simplified get_file_hash function
    current_hash = get_file_hash(filepath)
    
    if current_hash is None:
        print("[!] Integrity check failed because hash could not be calculated.")
        return

    print(f"  > File Hash:    {current_hash}")
    print(f"  > Expected Hash: {expected_hash}")
    
    if current_hash.lower() == expected_hash.lower():
        print("\n[+] SUCCESS: File integrity verified. Hashes match.")
    else:
        print("\n[!] WARNING: File integrity check FAILED. Hashes DO NOT match.")

def main():
    
    if len(sys.argv) not in [2, 3]:
        print("Usage:")
        print("  1. To GET a file's hash:")
        print(f"     python {sys.argv[0]} <file_path>")
        print("\n  2. To CHECK a file's hash:")
        print(f"     python {sys.argv[0]} <file_path> <expected_hash>")
        sys.exit(1)

    filepath = sys.argv[1]

    if not os.path.exists(filepath):
        print(f"Error: The file '{filepath}' does not exist.")
        sys.exit(1)

    # --- Mode 1: Get Hash ---
    if len(sys.argv) == 2:
        print(f"[*] Calculating SHA-256 hash for: {filepath}")
        # Call the simplified get_file_hash function
        file_hash = get_file_hash(filepath)
        if file_hash:
            print(f"\nHash: {file_hash}")
            
    # --- Mode 2: Check Hash ---
    elif len(sys.argv) == 3:
        expected_hash = sys.argv[2]
        # Call the simplified check_integrity function
        check_integrity(filepath, expected_hash)

if __name__ == "__main__":
    main()

