#!/usr/bin/env python3
"""rle_codec2 - Run-length encoding with byte-level and bit-level modes."""
import sys

def rle_encode(data):
    if not data: return b""
    result = bytearray()
    i = 0
    while i < len(data):
        val = data[i]
        count = 1
        while i + count < len(data) and data[i + count] == val and count < 255:
            count += 1
        result.append(count)
        result.append(val)
        i += count
    return bytes(result)

def rle_decode(data):
    result = bytearray()
    for i in range(0, len(data), 2):
        count = data[i]
        val = data[i + 1]
        result.extend([val] * count)
    return bytes(result)

def rle_encode_str(s):
    if not s: return ""
    result = []
    i = 0
    while i < len(s):
        c = s[i]
        count = 1
        while i + count < len(s) and s[i + count] == c:
            count += 1
        result.append(f"{count}{c}" if count > 1 else c)
        i += count
    return "".join(result)

def rle_decode_str(s):
    import re
    return re.sub(r"(\d+)(.)", lambda m: m.group(2) * int(m.group(1)), s)

def test():
    data = b"AAABBBCCDDDDDD"
    enc = rle_encode(data)
    assert rle_decode(enc) == data
    assert rle_encode(b"") == b""
    assert rle_decode(b"") == b""
    assert rle_encode_str("aaabbbccdd") == "3a3b2c2d"
    assert rle_decode_str("3a3b2c2d") == "aaabbbccdd"
    assert rle_encode_str("abc") == "abc"
    big = bytes([0] * 200 + [1] * 200)
    assert rle_decode(rle_encode(big)) == big
    print("rle_codec2: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: rle_codec2.py --test")
