#!/usr/bin/env python3
"""Offline self-check of the LLC close rule for crispy-mouse (v6).

Rate 0.05; close = sha256(prev || pack || text)[:16]. Stdlib only, no network,
no model pull. Flags mint/socket/layer_one/fetch/ue5_launch stay false.
Ports touched: none (not a quant file).
"""
import hashlib
import random

RATE = 0.05
FLAGS = {"mint": False, "socket": False, "layer_one": False, "fetch": False, "ue5_launch": False}
BIND = "127.0.0.1"


def close(prev: bytes, pack: bytes, text: bytes) -> str:
    return hashlib.sha256(prev + pack + text).hexdigest()[:16]


def close_alt(prev: bytes, pack: bytes, text: bytes) -> str:
    h = hashlib.sha256()
    for part in (prev, pack, text):
        h.update(part)
    return h.hexdigest()[:16]


def trit_pack(vals):
    out = bytearray()
    for i in range(0, len(vals), 5):
        n = 0
        for v in reversed(vals[i:i + 5]):
            n = n * 3 + (v + 1)
        out.append(n)
    return bytes(out)


def selftest(cases: int = 300) -> bool:
    rng = random.Random(5)
    prev = b"\x00" * 8
    for _ in range(cases):
        vals = [rng.choice((-1, 0, 1)) for _ in range(rng.randint(1, 40))]
        pack = trit_pack(vals)
        text = bytes(rng.getrandbits(8) for _ in range(rng.randint(0, 24)))
        a, b = close(prev, pack, text), close_alt(prev, pack, text)
        if a != b or len(a) != 16:
            return False
        prev = bytes.fromhex(a)
    return RATE == 0.05 and not any(FLAGS.values()) and BIND == "127.0.0.1"


if __name__ == "__main__":
    ok = selftest()
    print("close_rule_crispy_v6", "PASS" if ok else "FAIL", "rate", RATE)
    raise SystemExit(0 if ok else 1)
