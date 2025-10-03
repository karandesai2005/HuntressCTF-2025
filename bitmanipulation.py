#!/usr/bin/env python3

# This script decodes a binary string by interpreting it as 7-bit ASCII.

def decode_7bit_ascii(binary_string: str) -> str:
    """
    Decodes a binary string by processing it in 7-bit chunks.

    Args:
        binary_string: The input string of '1's and '0's.

    Returns:
        The decoded ASCII string.
    """
    decoded_flag = ""
    
    # Iterate through the binary string in steps of 7
    for i in range(0, len(binary_string), 7):
        # Get the 7-bit chunk
        chunk = binary_string[i:i+7]
        
        # Ensure the chunk is a full 7 bits long to avoid errors
        if len(chunk) == 7:
            # 1. Convert the binary chunk (base 2) to a decimal number
            decimal_value = int(chunk, 2)
            
            # 2. Convert the decimal number to its ASCII character
            # 3. Append the character to our result
            decoded_flag += chr(decimal_value)
            
    return decoded_flag

# The binary string from the challenge prompt
challenge_binary = "11001101101100110000111001111111011011001011000110110011011001111000110110001011011001110011100001110010111000101100100110011001100101100101110010101100110110001110010101100110111000011100101101011100100011010101110010110110011011011001000111001011001111001101111101"

# Call the function and print the result
flag = decode_7bit_ascii(challenge_binary)
print(f"✅ Decoded Flag: {flag}")