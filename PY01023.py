import math

def chuyen(res):
    can = int(math.sqrt(res))
    ans = "1"
    for i in range(2,can+1):
        dem=0
        if res%i==0:
            while res%i==0:
                dem+=1
                res/=i
            ans+=" * " + str(i)+"^"+str(dem)
    if res!=1:
        ans +=" * " +str(int(res)) +"^"+"1"
    return ans

if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        s = input()
        print(chuyen(int(s)))
