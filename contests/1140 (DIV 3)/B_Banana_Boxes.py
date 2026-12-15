t = int(input())

for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))

    pos = [0] * n
    for i, j in enumerate(p):
        pos[j] = i + 1

    dist = 0
    # dist += (posn of max value banana- 1)

    for x in range(n - 1, -1, -1):
        dist += abs(pos[x] - pos[x - 1])
