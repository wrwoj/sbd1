import struct
import base64

def encode_float64_to_base64(value):
    binary = struct.pack('>d', value)
    return base64.b64encode(binary).decode('ascii')

def decode_float64_from_base64(b64_string):
    binary = base64.b64decode(b64_string)
    value = struct.unpack('>d', binary)[0]
    return value

original = 42.42
encoded = encode_float64_to_base64(original)
decoded = decode_float64_from_base64(encoded)

print(f"Original: {original}")
print(f"Encoded: {encoded}")
print(f"Decoded: {decoded}")

