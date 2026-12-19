import os, sys, math, random
from math import gcd

# Deterministic Miller-Rabin for < 2^64
BASES = [2,3,5,7,11,13,17,19,23,29,31,37]
SMALL = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]

def is_prime(n):
    if n < 2: return False
    for p in SMALL:
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    rng = random.Random(n)
    while True:
        y = rng.randrange(1, n); c = rng.randrange(1, n); m = 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n); k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n: return g

def factor(n, out):
    if n == 1: return
    if is_prime(n): out.append(n); return
    d = pollard(n)
    factor(d, out); factor(n // d, out)

def sigma(x):
    if x == 1: return 1
    fs = []
    n = x
    for p in SMALL:
        if p * p > n: break
        while n % p == 0:
            fs.append(p); n //= p
    if n > 1: factor(n, fs)
    fs.sort()
    result = 1; i = 0
    while i < len(fs):
        j = i; s = 1; pw = 1
        while j < len(fs) and fs[j] == fs[i]:
            pw *= fs[i]; s += pw; j += 1
        result *= s; i = j
    return result

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = None; data = None
    try:
        for f in os.listdir(in_dir):
            if f.endswith('.in'):
                name = f[:-3]
                data = open(os.path.join(in_dir, f), 'rb').read()
                break
    except OSError:
        pass
    if data is None:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        out = ''
    else:
        n = nums[0]; xs = nums[1:1 + n]
        out = '\n'.join(str(sigma(x)) for x in xs) + '\n'
    if name:
        os.makedirs(out_dir, exist_ok=True)
        open(os.path.join(out_dir, name + '.out'), 'w').write(out)
    else:
        sys.stdout.write(out)

main()
