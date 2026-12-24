# FAILED
# Doesnt account for rows being interchangable

t = int(input(""))
while t > 0:
    m, n = map(int, input().split())

    mat = []
    ans = "YES"

    for i in range(n):
        layer = list(input())
        mat.append(layer)

    for i in range(n - 1):
        for j in range(m):
            if mat[i + 1][j] == "#":
                ans = "YES"
            else:
                ans = "NO"

        print(ans)
    t -= 1
