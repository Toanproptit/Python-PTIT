if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        s = input()
        ans =""
        res = 10**20
        for x in s:
            if x.isdigit():
                ans+=x
            else:
                if ans != "":
                    res = min (res,int(ans))
                    ans = ""
        if ans !="":
                res = min (res,int(ans))

        print(res)