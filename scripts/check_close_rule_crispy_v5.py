#!/usr/bin/env python3
"""Close-rule check for crispy-mouse v5 (offline, stdlib, additive).

Rate 0.05; close rule sha256(prev || pack || text)[:16].
Ports touched: none (no quant ports); named for guard 6: Home, OSai, FieldCore, Flagstaff, JuniorLLM.
Guards: mint, socket, layer_one, fetch, ue5_launch all false; any bind is 127.0.0.1.
"""
import hashlib, random, sys

RATE = 0.05
BIND = "127.0.0.1"
FLAGS = {"mint": False, "socket": False, "layer_one": False, "fetch": False, "ue5_launch": False}


def close_a(prev: bytes, pack: bytes, text: bytes) -> str:
    return hashlib.sha256(prev + pack + text).hexdigest()[:16]


def close_b(prev: bytes, pack: bytes, text: bytes) -> str:
    h = hashlib.sha256()
    for part in (prev, pack, text):
        h.update(part)
    return h.hexdigest()[:16]


def selftest(n: int = 500) -> int:
    rng = random.Random(5)
    for _ in range(n):
        p, k, t = (bytes(rng.randrange(256) for _ in range(rng.randrange(0, 40))) for _ in range(3))
        a, b = close_a(p, k, t), close_b(p, k, t)
        assert a == b and len(a) == 16
    assert RATE == 0.05 and BIND == "127.0.0.1" and not any(FLAGS.values())
    assert close_a(b"", b"", b"") == hashlib.sha256(b"").hexdigest()[:16]
    print(f"OK rate={RATE} bind={BIND} cases={n} engines_agree=True")
    return 0


if __name__ == "__main__":
    sys.exit(selftest())
