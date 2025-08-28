t = int(input())
for i in range(t):
    a = list(map(int,input()))
    for i in range(len(a)-1,-1,-1):
        # print(a[i],end=" ")
        if(i!=0):
            if a[i]>=5:
                a[i-1]+=1
                a[i]=0
            else : a[i]=0       
    for i in a:
        print(i,end="")
    print()