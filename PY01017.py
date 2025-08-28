if __name__ == '__main__':
    t = int(input())
    while t > 0:
        s = input().strip()
        ans = ""
        dem = 1
        for i in range(1, len(s)):
            if s[i] == s[i-1]:
                dem += 1
            else:
                ans += str(dem) + s[i-1]
                dem = 1
        ans += str(dem) + s[-1]
        print(ans)
        t -= 1