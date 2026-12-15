t = int(input(""))


def prime(num):
    count = 0  # no of divisors
    for i in range(1, int(num / 2) + 1):
        if num % i == 0:
            count += 1
    return count == 1  # only 1 divisor: true


for _ in range(t):
    seen = set()
    n = int(input(""))
    p = []
    output = 0

    for i in range(1, n + 1):
        if output == -1:
            break
        x = 1
        if i == 1:
            x += 1
            while x <= n:
                if prime(x) == False and x not in seen:
                    break
                x += 1
            else:
                output = -1
                break
            p.append(x)
            seen.add(x)
        elif prime(i) == True:
            x += 1
            while x <= n:
                if x in seen:
                    x += 1
                else:
                    break
            else:
                output = -1
                break
            p.append(x)
            seen.add(x)
        else:
            while x <= n:
                if prime(x * i) == True or x in seen:
                    x += 1
                    continue
                else:
                    p.append(x)
                    seen.add(x)
                    break
            else:
                output = -1
                break

    if output == -1:
        print(-1)
    else:
        print(*p)
