if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = int(input())
        s = list(map(int, input().split()))
        s.sort()
        res = 0
        for i in range(len(s)):
            l = i+1
            r = n-1
            x = s[i]
            while l<r:
                if s[l]+s[r]+x==0:
                    res+=1
                    l+=1
                elif s[l]+s[r]+x<0:
                    l+=1
                else:
                    r-=1
        print(res)
