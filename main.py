# sigma(X): sum of positive divisors for up to 128 integers < 2^62.
# Deterministic Miller-Rabin for <2^64 + Pollard-Brent factorization.
import os
from math import gcd

SMALL = []
_sieve = [True] * 1000
for _i in range(2, 1000):
    if _sieve[_i]:
        SMALL.append(_i)
        for _j in range(_i * _i, 1000, _i):
            _sieve[_j] = False

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, ys, r, q, g = 2, 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)

def sigma(n):
    fac = []
    m = n
    for p in SMALL:
        if p * p > m:
            break
        while m % p == 0:
            fac.append(p)
            m //= p
    if m > 1:
        factor(m, fac)
    fac.sort()
    total, i = 1, 0
    while i < len(fac):
        j, s, pw = i, 1, 1
        while j < len(fac) and fac[j] == fac[i]:
            pw *= fac[i]
            s += pw
            j += 1
        total *= s
        i = j
    return total

def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(idir) if f.endswith(".in")][0]
    data = open(os.path.join(idir, name), "rb").read().split()
    nums = [int(t) for t in data[1:1 + int(data[0])]]
    cache = {}
    lines = []
    for x in nums:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    os.makedirs(odir, exist_ok=True)
    with open(os.path.join(odir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
