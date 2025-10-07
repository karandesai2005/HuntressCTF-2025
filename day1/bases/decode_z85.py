#!/usr/bin/env python3
"""
brute_z85_pad.py

Auto-strip whitespace from Z85 input, compute needed padding to reach length % 5 == 0,
brute-force the missing final characters from the Z85 alphabet, decode, and search for
flag{[0-9a-f]{32}}.

Usage:
  python brute_z85_pad.py -f encoded.txt
  python brute_z85_pad.py "K19X...."

Notes:
  - This tries all combinations of the missing characters (if missing <= 4).
  - For 2 missing chars it will try 85^2 = 7,225 possibilities (fast).
"""
import sys
import argparse
import re
from itertools import product

Z85_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-:+=^!/*?&<>()[]{}@%$#"
Z85_INDEX = {ch: i for i, ch in enumerate(Z85_ALPHABET)}
FLAG_RE = re.compile(rb"flag\{[0-9a-fA-F]{32}\}")  # accept upper/lower hex

def z85_decode_block(block5: str) -> bytes:
    val = 0
    for ch in block5:
        if ch not in Z85_INDEX:
            raise ValueError(f"Invalid Z85 char: {ch!r}")
        val = val * 85 + Z85_INDEX[ch]
    return bytes([(val >> 24) & 0xFF,
                  (val >> 16) & 0xFF,
                  (val >> 8) & 0xFF,
                  val & 0xFF])

def z85_decode(s: str) -> bytes:
    s_clean = "".join(s.split())
    if len(s_clean) % 5 != 0:
        raise ValueError("Length not multiple of 5")
    out = bytearray()
    for i in range(0, len(s_clean), 5):
        out.extend(z85_decode_block(s_clean[i:i+5]))
    return bytes(out)

def find_flags(b: bytes):
    return [m.group(0).decode('ascii') for m in FLAG_RE.finditer(b)]

def brute_pad_and_decode(base_s: str, pad_len: int):
    s_clean = "".join(base_s.split())
    # sanity: ensure existing chars are in alphabet (except some allowed symbols could be present)
    for ch in s_clean:
        if ch not in Z85_INDEX:
            # allow slash and other common ones? No — treat as invalid input
            pass

    total = 85 ** pad_len
    tried = 0
    # iterate all combinations, but do outer loop on first char for slightly nicer progress prints
    for combo in product(Z85_ALPHABET, repeat=pad_len):
        pad = "".join(combo)
        candidate = s_clean + pad
        tried += 1
        # Optionally show progress every 1000 tries
        if tried % 1000 == 0:
            print(f"[+] Tried {tried}/{total} pads... (last pad: {pad})", file=sys.stderr)
        try:
            decoded = z85_decode(candidate)
        except Exception:
            continue
        flags = find_flags(decoded)
        if flags:
            print("[+] FOUND FLAG(S):")
            for f in flags:
                print(f)
            print("[+] Successful padding:", repr(pad))
            # Optionally save decoded bytes
            with open("decoded_output.bin", "wb") as out:
                out.write(decoded)
            return True
    return False

def main():
    p = argparse.ArgumentParser(description="Brute-force final Z85 padding and search for flag{32-hex}.")
    p.add_argument("-f", "--file", help="Read Z85 data from file")
    p.add_argument("z85", nargs="?", help="Z85 string (or omit to read from stdin if -f not used)")
    args = p.parse_args()

    if args.file:
        s = open(args.file, "r", encoding="utf-8").read()
    elif args.z85:
        s = args.z85
    else:
        s = sys.stdin.read()

    s_clean = "".join(s.split())
    L = len(s_clean)
    rem = L % 5
    if rem == 0:
        print(f"[!] Input length {L} already multiple of 5. Attempting a direct decode.")
        try:
            dec = z85_decode(s_clean)
            flags = find_flags(dec)
            if flags:
                print("[+] Found flags:", flags)
            else:
                print("[-] No flags found in direct decode. Saved to decoded_output.bin")
                with open("decoded_output.bin", "wb") as out:
                    out.write(dec)
        except Exception as e:
            print("[!] Direct decode error:", e)
        return

    pad_len = (5 - rem) % 5
    if pad_len == 0:
        print("[!] Unexpected: pad_len computed as 0 but rem != 0. Exiting.")
        return
    if pad_len > 4:
        print(f"[!] Need to pad {pad_len} characters (>4). This script only handles pad <= 4.")
        return

    print(f"[+] Input length: {L} (needs {pad_len} more chars to be multiple of 5).")
    print(f"[+] Will brute-force {pad_len} padding chars -> {85**pad_len} candidates.")

    success = brute_pad_and_decode(s_clean, pad_len)
    if not success:
        print("[-] Exhausted all padding candidates; no flag found.")

if __name__ == "__main__":
    main()
