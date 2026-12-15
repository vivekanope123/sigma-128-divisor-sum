import os
from math import gcd

P = [n for n in range(2, 256) if all(n % p for p in range(2, n))]


def prime(n):
    odd = n - 1
    twos = 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % n == 0:
            continue
        v = pow(base, odd, n)
        if v == 1 or v == n - 1:
            continue
        for _ in range(twos - 1):
            v = v * v % n
            if v == n - 1:
                break
        else:
            return 0
    return 1


def rho(n):
    for c in range(1, 999):
        y = 2
        r = 1
        d = 1
        while d == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and d == 1:
                ys = y
                q = 1
                for _ in range(32):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                d = gcd(q, n)
                k += 32
            r *= 2
        if d < n:
            return d
        d = 1
        while d == 1:
            ys = (ys * ys + c) % n
            d = gcd(x - ys, n)
        if d < n:
            return d


def split(n, out):
    if prime(n):
        out.append(n)
        return
    d = rho(n)
    split(d, out)
    split(n // d, out)


def sigma(n):
    out = []
    for p in P:
        if n == 1:
            break
        if p * p > n:
            out.append(n)
            break
        while n % p == 0:
            out.append(p)
            n //= p
    else:
        if n > 1:
            split(n, out)
    total = 1
    for p in set(out):
        e = out.count(p)
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


in_dir = os.getenv("MAKEFUN_INPUT_DIR") or "/input"
out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
name = os.listdir(in_dir)[0]
values = list(map(int, open(in_dir + "/" + name, "rb").read().split()))
cache = {}
lines = []
for n in values[1:values[0] + 1]:
    if n not in cache:
        cache[n] = str(sigma(n))
    lines.append(cache[n])
open(out_dir + "/" + name[:-3] + ".out", "w").write("\n".join(lines) + "\n")
os._exit(0)
