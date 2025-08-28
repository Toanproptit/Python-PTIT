if __name__ == '__main__':
    i = int(input())
    for i in range(0,i):
        ok = 0
        a = list(map(int,input()))
        for x in a:
            if int(x) not in [4,7]:
                ok=1
                break
        # print(ok,end=" ")
        if ok==0:print("YES")
        else: print("NO")