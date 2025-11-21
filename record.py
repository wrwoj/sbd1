import struct

from encoding import encode_float64_to_base64, decode_float64_from_base64

class Record:
    FORMAT = '>6d'
    SIZE = struct.calcsize(FORMAT)

    def __init__(self, a0, a1, a2, a3, a4, x):
        self.a0 = float(a0)
        self.a1 = float(a1)
        self.a2 = float(a2)
        self.a3 = float(a3)
        self.a4 = float(a4)
        self.x = float(x)

    def to_bytes(self):
        values = [self.a0, self.a1, self.a2, self.a3, self.a4, self.x]
        return ''.join(encode_float64_to_base64(v) for v in values)

    @classmethod
    def from_base64_string(cls, b64_string):
        floats = []
        for i in range(0, len(b64_string), 12):
            chunk = b64_string[i:i + 12]
            floats.append(decode_float64_from_base64(chunk))
        if len(floats) != 6:
            raise ValueError("Nieprawidłowa liczba wartości float64 w ciągu Base64")
        return cls(*floats)

    def __lt__(self, other):
        if not isinstance(other, Record):
            return NotImplemented
        return (self.a0, self.a1, self.a2, self.a3, self.a4, self.x) < (other.a0, other.a1, other.a2, other.a3,
                                                                        other.a4, other.x)

    def __eq__(self, other):
        if not isinstance(other, Record):
            return NotImplemented
        return (self.a0, self.a1, self.a2, self.a3, self.a4, self.x) == (other.a0, other.a1, other.a2, other.a3,
                                                                         other.a4, other.x)


def __repr__(self):
        return f"Rekord(a0={self.a0}, a1={self.a1}, a2={self.a2}, a3={self.a3}, a4={self.a4}, x={self.x})"
