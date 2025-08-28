if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        s = input()
        ans =""
        res = 0
        for x in s:
            if x.isdigit():
                ans+=x
            else:
                if ans != "":
                    res = max (res,int(ans))
                    ans = ""
        if ans !="":
                res = max (res,int(ans))

        print(res)