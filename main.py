import base64
import zlib
import gzip
import re
import math

# Step 0 — read file
with open("encoded.txt", "r") as f:
    data = f.read().strip()

print("[+] Loaded encoded.txt")

# Step 1 — Base64 decode
try:
    decoded = base64.b64decode(data)
    print("[+] Base64 decoded successfully")
except Exception as e:
    print("[-] Base64 decode failed:", e)
    exit()

# Step 2 — show first bytes (VERY IMPORTANT)
print("\n[+] First 16 bytes (hex):")
print(decoded[:16].hex())

# Step 3 — try zlib
try:
    z = zlib.decompress(decoded)
    print("\n[+] ZLIB decompressed!")
    print(z[:200])
except:
    print("[-] Not zlib")

# Step 4 — try gzip
try:
    g = gzip.decompress(decoded)
    print("\n[+] GZIP decompressed!")
    print(g[:200])
except:
    print("[-] Not gzip")

# Step 5 — extract readable strings
print("\n[+] Extracted strings:")
strings = re.findall(rb"[ -~]{4,}", decoded)
for s in strings[:20]:
    print(s)

# Step 6 — entropy check
def entropy(data):
    probs = [float(data.count(c)) / len(data) for c in set(data)]
    return -sum([p * math.log2(p) for p in probs])

print("\n[+] Entropy:", entropy(decoded))