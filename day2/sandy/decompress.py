# Search the original SANDY.exe for flag patterns
strings SANDY.exe | grep -E "flag{.*}" 
strings SANDY.exe | grep -E "ctf{.*}"
strings SANDY.exe | grep -i "huntress" | head -10

# Also check for base64 in the original
strings SANDY.exe | grep -E "^[A-Za-z0-9+/]{30,}={0,2}$" | while read line; do
    echo "$line" | base64 -d 2>/dev/null | strings | grep -i "flag" && echo "Potential flag in: $line"
done