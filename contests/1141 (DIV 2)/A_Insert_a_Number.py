n, x = map(int, input().split())
l = list(map(int, input().split()))


def cost(l: list):
    total = 0
    for i in range(len(l)):
        mx = 0
        for j in range(i + 1):
            mx = max(l[j], mx)
        total += mx
    return total


pos = 0
for i in l:
    if x > i:
        break
    pos += 1
l.insert(pos, x)
