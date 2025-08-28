if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        s = input()
        ok = 0
        for i in range(len(s)):
            if s[i].isalpha():
                ok=1
                print("NO")
                break
            else:
                n = int(s[i])
                if n !=0 and n != 1 and n!=2:
                    ok = 1
                    print("NO")
                    break
        if ok==0:
            print("YES")