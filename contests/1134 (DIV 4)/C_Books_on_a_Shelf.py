t = int(input(""))

for _ in range(t):
    gay = int(input(""))
    x = list(map(int, input().split(" ")))
    l1, l2 = [], []
    seen = set()
    visible = 0

    l = 0  # l1 largest val counter
    # CREATE Ascending l1
    for i in x:
        if i not in seen:
            l1.append(i)
            seen.add(i)
            l = max(l, int(i))
            visible += 1
        else:
            l2.append(i)

    l1.sort()
    l2.sort(reverse=True)

    # if l2 exists, descending unique elemts are visible
    if l2:
        prev = l2[0]
        visible += 1
        for j in l2:
            if j < prev:
                l1.append(j)
                visible += 1
            else:
                l1.append(j)
            prev = j

    print(visible)
    for i in l1:
        print(i, end=" ")
    print("")
