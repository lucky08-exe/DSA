t = int(input())

while t > 0:
    a, d, l, r, k = map(int, input().split())

    n = 0

    while a < l and n < k:
        n += 1
        a += d

    if n == k:
        ans = a - d
    elif a <= r:
        ans = (r + 1) + (k - n - 1) * d
    else:
        ans = a + (k - n - 1) * d

    print(ans)
    t -= 1
