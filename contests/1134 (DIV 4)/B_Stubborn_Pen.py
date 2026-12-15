t = int(input(""))


def change(pos):
    if pos == "R":
        return "B"
    else:
        return "R"


for _ in range(t):
    count = 0
    pos = "R"
    len = input("")
    x = list(input(""))

    for i in x:
        if i != pos:
            count += 1
            pos = change(pos)
        pos = change(pos)
    print(count)
