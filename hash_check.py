import sys
import hashlib
import random
import string

def random_hash():
    rand_str = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    return hashlib.sha256(rand_str.encode()).hexdigest()

def find_hash():
    for i in range(1000):
        h = random_hash()

        if h.startswith("00"):
            print(f"Hash found after {i+1} attempts: {h}")
            return True

    print("No hash starting with two zeros was found after 1000 attempts.")
    return False

if __name__ == "__main__":
    passed = find_hash()
    if passed:
        print("Test PASSED ✅")
        sys.exit(0)
    else:
        print("Test FAILED ❌")
        sys.exit(1)
