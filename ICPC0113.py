a=[0]*1000005

def sang():
    a[0]=a[1]=1
    for i in range(2,1000):
        if a[i]==0:
            for j in range(i*i,1000005,i):
                a[j]=1


if __name__ == '__main__':
    sang()
    t = int(input())
    while t > 0:
        t -= 1
        n = int(input())
        for i in range(2,n):
            if(a[i]==0):
                k = int(str(i)[::-1])
                if(k>i and a[k]==0 and k<n):
                    print(i, k ,end=" ")
        print()
