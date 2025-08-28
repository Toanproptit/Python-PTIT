if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = input()
        res = 0
        for i in n:
            res+=int(i)
        s = str(res)
        if s == s[::-1] and len(s)>1:
            print("YES")
        else:
            print("NO")