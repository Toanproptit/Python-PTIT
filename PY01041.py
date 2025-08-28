def check(res):
    n = len(res)
    l, r = 0, n - 1
    while l + 1 < n and res[l] < res[l + 1]:
        l += 1
    while r - 1 >= 0 and res[r] < res[r - 1]:
        r -= 1
    return l == r and l!=n-1 and l!=0

if __name__ == "__main__":
    t = int(input())
    while t > 0:
        t -= 1
        s = input().strip()
        if check(s):
            print("YES")
        else:
            print("NO")
