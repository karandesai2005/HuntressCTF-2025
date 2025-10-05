#!/usr/bin/env python3
import re
import sys

def extract_autoit(exe_file):
    with open(exe_file, 'rb') as f:
        data = f.read()
    
    # Look for AU3 header
    au3_header = b'AU3!EA05'
    index = data.find(au3_header)
    
    if index == -1:
        print("AU3 header not found")
        return
    
    print(f"Found AU3 header at offset: 0x{index:x}")
    
    # The script data starts after the header
    script_start = index + len(au3_header)
    script_data = data[script_start:]
    
    # Write raw extracted data
    with open('extracted.au3', 'wb') as f:
        f.write(script_data)
    print("Raw script data written to extracted.au3")
    
    # Try to find readable strings in the extracted data
    print("\nSearching for readable strings in extracted data...")
    strings_found = re.findall(b'[\\x20-\\x7e]{10,}', script_data)
    
    for s in strings_found[:30]:
        try:
            decoded = s.decode('ascii', errors='ignore')
            if any(keyword in decoded.lower() for keyword in ['flag', 'ctf', 'huntress', 'sandy', 'crypto', 'wallet']):
                print(f"INTERESTING: {decoded}")
            else:
                print(decoded)
        except:
            pass

if __name__ == "__main__":
    extract_autoit('SANDY.exe')