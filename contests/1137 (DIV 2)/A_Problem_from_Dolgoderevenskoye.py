t = int(input())

for _ in range(t):
    num = int(input())

    if num % 2 == 0 and num % 4 != 0:
        print("no")
    else:
        print("yes")
