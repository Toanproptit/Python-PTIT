if __name__ == '__main__':
    s = input().split()
    a , k , n = int(s[0]),int(s[1]),int(s[2])
    ok = False
    if a>=n : ok = True
    else:
        if n-a < k: 
            ok =True
        else:
            nguyen1 = a//k
            nguyen2 = n//k
            du= a % k 
            # print(du)
            if du ==0:
                for i in range(nguyen2-nguyen1):
                    du+=k
                    print(du,end=" ")
            else:
                du = k-du
                for i in range(nguyen2-nguyen1):
                    print(du,end=" ")
                    du+=k
    if ok==True: print(-1)