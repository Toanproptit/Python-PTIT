if __name__ == '__main__':
    t = int(input())
    while t>0:
        s = input()
        ok = True
        for i in range(1,len(s)):
            if s[i] < s[i-1]:
                ok =False
                print("NO")
                break
        if ok == True : print("YES")
        t-=1