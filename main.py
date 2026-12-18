#!/usr/bin/env python3
"""Divisor-sum sprint entry: read the case file from /input, write sigma(X) lines
to /output under the matching .out name.

Fast exact factorisation for 64-bit X, Python 3.13 stdlib only:
- trial division by the primes below 2^16, sieved once at startup;
- deterministic Miller-Rabin to the seven bases that decide every n < 2^64
  (bases equal to n are skipped, the classic small-n trap);
- perfect-power shortcut: exact integer square and cube tests before rho;
- Pollard-Brent rho with batched gcds and a fixed ladder of constants, so a
  cycle that closes without a factor restarts on another constant;
- answers memoised per X (the same X may appear more than once).

No randomness and no wall-clock dependence: both graded runs write the same
bytes. Sums are exact Python integers, so totals past 2^63 and 2^64 stay right.
"""
import os
from math import gcd, isqrt


def _sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(2, limit + 1) if flags[i]]


PRIMES = _sieve(65536)


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_brent(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in (1, 3, 7, 11, 17, 23, 31, 41, 59, 83):
        y = 2
        m = 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            y = ys
            while g == 1:
                y = (y * y + c) % n
                g = gcd(x - y, n)
        if 1 < g < n:
            return g
    raise RuntimeError("pollard failed")


def _factor(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        _factor(r, out)
        out[r] = out.get(r, 0) + 1
        return
    c = round(n ** (1 / 3))
    for k in (c - 1, c, c + 1):
        if k > 1 and k ** 3 == n:
            _factor(k, out)
            out[k] = out.get(k, 0) + 2
            return
    d = _pollard_brent(n)
    _factor(d, out)
    _factor(n // d, out)


def sigma(x):
    fac = {}
    for p in PRIMES:
        if p * p > x:
            break
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            fac[p] = e
    _factor(x, fac)
    total = 1
    for p, e in fac.items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(inp)
    fid = names[0]
    oid = fid[:-3] + ".out" if fid.endswith(".in") else fid
    with open(os.path.join(inp, fid), "rb") as f:
        raw = f.read().split()
    n = int(raw[0])
    cache = {}
    res = []
    for tok in raw[1 : n + 1]:
        x = int(tok)
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        res.append(v)
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, oid), "w") as f:
        f.write("\n".join(map(str, res)) + "\n")


if __name__ == "__main__":
    main()
