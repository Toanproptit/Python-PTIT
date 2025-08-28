if __name__ == '__main__':
    t = int(input())
    while t>0:
        s = input()
        ans = ""
        for i in range(len(s)):
            if s[i].isdigit():
                ans += s[i-1]*int(s[i])
        print(ans)
        t-=1