B64_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
B64_CHAR_TO_VAL = {char: i for i, char in enumerate(B64_ALPHABET)}

def encode(data: bytes) -> str:
    """Encodes a bytes object into a Base64 string use bit manipulation."""
    if not data:
        return ""
    
    encoded_chars = []
    length = len(data)
    
    # Process 3 bytes (24 bits) at a time
    for i in range(0, length - length % 3, 3):
        # Combine 3 bytes into a 24-bit integer
        val = (data[i] << 16) | (data[i+1] << 8) | data[i+2]
        
        # Extract 4 6-bit values and map them to their Base64 characters
        encoded_chars.append(B64_ALPHABET[(val >> 18) & 0x3F])
        encoded_chars.append(B64_ALPHABET[(val >> 12) & 0x3F])
        encoded_chars.append(B64_ALPHABET[(val >> 6) & 0x3F])
        encoded_chars.append(B64_ALPHABET[val & 0x3F])
        
    remainder = length % 3
    if remainder == 1:
        # Handle 1 remaining byte: padded with two '=' characters
        val = data[-1] << 16
        encoded_chars.append(B64_ALPHABET[(val >> 18) & 0x3F])
        encoded_chars.append(B64_ALPHABET[(val >> 12) & 0x3F])
        encoded_chars.append("==")
    elif remainder == 2:
        # Handle 2 remaining bytes: padded with one '=' character
        val = (data[-2] << 16) | (data[-1] << 8)
        encoded_chars.append(B64_ALPHABET[(val >> 18) & 0x3F])
        encoded_chars.append(B64_ALPHABET[(val >> 12) & 0x3F])
        encoded_chars.append(B64_ALPHABET[(val >> 6) & 0x3F])
        encoded_chars.append("=")
        
    return "".join(encoded_chars)


def decode(b64_string: str) -> bytes:
    """Decodes a Base64 string back into bytes using bit manipulation."""
    # Strip any whitespace (like newlines) from the Base64 string
    b64_string = "".join(b64_string.split())
    if not b64_string:
        return b""
        
    padding_len = 0
    if b64_string.endswith("=="):
        padding_len = 2
        b64_string = b64_string[:-2] + "AA"  # 'A' maps to 0 in Base64
    elif b64_string.endswith("="):
        padding_len = 1
        b64_string = b64_string[:-1] + "A"
        
    if len(b64_string) % 4 != 0:
        raise ValueError("Invalid Base64 string length.")
        
    decoded_bytes = bytearray()
    
    # Process 4 Base64 characters (24 bits) at a time
    for i in range(0, len(b64_string), 4):
        val = (
            (B64_CHAR_TO_VAL[b64_string[i]] << 18) |
            (B64_CHAR_TO_VAL[b64_string[i+1]] << 12) |
            (B64_CHAR_TO_VAL[b64_string[i+2]] << 6) |
            B64_CHAR_TO_VAL[b64_string[i+3]]
        )
        
        # Extract 3 bytes from the 24-bit integer
        decoded_bytes.append((val >> 16) & 0xFF)
        decoded_bytes.append((val >> 8) & 0xFF)
        decoded_bytes.append(val & 0xFF)
        
    # Remove the padded bytes if necessary
    if padding_len > 0:
        del decoded_bytes[-padding_len:]
        
    return bytes(decoded_bytes)
