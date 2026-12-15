t = int(input())

for _ in range(t):
    n = int(input(""))
    nums = list(map(int, input().split()))

    for i in range(len(nums) + 1):
        if (2 + 3 * i) in nums:
            nums.remove(2 + 3 * i)

    if len(nums) == 0:
        print(-1)
    else:
        nums.sort()
        print(nums[0])
