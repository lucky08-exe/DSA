def prime_factors(n):
    factors = {}
    i = 2

    while i * i <= n:
        while n % i == 0:
            factors[i] = factors.get(i, 0) + 1
            n //= i
        i += 1

    if n > 1:
        factors[n] = factors.get(n, 0) + 1

    return factors


t = int(input())
while t > 0:
    a, b = map(int, input().split())
    fa = prime_factors(a)
    fb = prime_factors(b)
    fc = {}
    for p, x in fa.items():
        y = fb.get(p, 0)

        if min(x, y) > 0:
            fc[p] = min(x, y)

    print(fc)
