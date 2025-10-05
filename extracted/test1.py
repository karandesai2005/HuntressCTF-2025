import base64

def xor_decrypt(ciphertext_bytes, key_bytes):
    decrypted_bytes = bytearray()
    key_length = len(key_bytes)
    for i, byte in enumerate(ciphertext_bytes):
        decrypted_byte = byte ^ key_bytes[i % key_length]
        decrypted_bytes.append(decrypted_byte)
    return bytes(decrypted_bytes)

b64_ciphertext = 'zGdgT6GHR9uXJ682kdam1A5TbvJP/Ap87V6JxICzC9ygfX2SUoIL/W5cEP/xekJTjG+ZGgHeVC3clgz9x5X5mgWLGNkga+iixByTBkka0xbqYs1TfOVzk2buDCjAesdisU887p9URkOL0rDve6qe7gjyab4H25dPjO+dVYkNuG8wWQ=='
b64_key = 'me6Fzk0HR9uXTzzuFVLORM2V+ZqMbA=='

ciphertext = base64.b64decode(b64_ciphertext)
key = base64.b64decode(b64_key)

decrypted_result = xor_decrypt(ciphertext, key)

# CHANGE THIS PART: Print the hex representation
print(decrypted_result.hex())