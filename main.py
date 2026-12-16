import os
from math import gcd, isqrt

_PRIMES = []
_primes = bytearray(b'\x01') * 1000
_primes[0:2] = b'\x00\x00'
for _i in range(2, 32):
    if _primes[_i]:
        _primes[_i * _i:1000:_i] = bytes(len(_primes[_i * _i:1000:_i]))
for _i in range(2, 1000):
    if _primes[_i]:
        _PRIMES.append(_i)

_PRIMORIAL = 1
for _p in _PRIMES:
    _PRIMORIAL *= _p

def _is_prime(n):
    if n < 2:
        return False
    if n < 4759123141:
        _bases = (2, 7, 61)
    elif n < 2152302898747:
        _bases = (2, 3, 5, 7, 11)
    else:
        _bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _bases:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        _witness = True
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                _witness = False
                break
        if _witness:
            return False
    return True

def _brent(n):
    c = 7
    while True:
        y = 2
        r = 1
        q = 1
        m = 128
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                limit = k + m
                if limit > r:
                    limit = r
                for _ in range(k, limit):
                    y = (y * y + c) % n
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k = limit
            r *= 2
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
                if g > 1:
                    break
        if g != n:
            return g
        c += 1

def _factor(n, mult, fac):
    if n == 1:
        return
    s = isqrt(n)
    if s * s == n:
        _factor(s, mult * 2, fac)
        return
    if _is_prime(n):
        fac[n] = fac.get(n, 0) + mult
        return
    t = int(round(n ** (1 / 3)))
    for c in (t - 1, t, t + 1, t + 2):
        if c > 0 and c * c * c == n:
            _factor(c, mult * 3, fac)
            return
    d = _brent(n)
    _factor(d, mult, fac)
    _factor(n // d, mult, fac)

def _sigma_of(n):
    fac = {}
    g = gcd(n, _PRIMORIAL)
    if g > 1:
        for p in _PRIMES:
            if g % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                fac[p] = e
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
    if n > 1:
        _factor(n, 1, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total

def main():
    input_dir = '/input'
    fname = None
    for name in os.listdir(input_dir):
        if name.endswith('.in'):
            fname = name
            break
    input_path = fname and os.path.join(input_dir, fname)
    with open(input_path, 'rb') as f:
        data = f.read()
    parts = data.split()
    n = int(parts[0])
    values = [int(x) for x in parts[1:1 + n]]
    cache = {}
    out = []
    for x in values:
        v = cache.get(x)
        if v is None:
            v = str(_sigma_of(x))
            cache[x] = v
        out.append(v)
    base = fname[:-3]
    with open('/output/' + base + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
