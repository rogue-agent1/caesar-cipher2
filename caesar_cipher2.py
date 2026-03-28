#!/usr/bin/env python3
"""caesar_cipher2 - Caesar cipher with brute force option."""
import sys

def shift(text, n, decrypt=False):
    if decrypt: n = -n
    result = []
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            result.append(chr((ord(c) - base + n) % 26 + base))
        else: result.append(c)
    return "".join(result)

if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: caesar_cipher2 <encrypt|decrypt|brute> <text> [shift]"); sys.exit(1)
    cmd = sys.argv[1]; text = " ".join(sys.argv[2:-1]) if cmd != "brute" else " ".join(sys.argv[2:])
    if cmd == "brute":
        for i in range(26): print(f"Shift {i:2d}: {shift(text, i)}")
    elif cmd == "encrypt":
        n = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 13
        print(shift(text, n))
    elif cmd == "decrypt":
        n = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 13
        print(shift(text, n, decrypt=True))
