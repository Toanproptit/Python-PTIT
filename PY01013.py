import math

def nto(n):
    for i in range(2,int(math.sqrt(n)+1)):
        if n%i==0:
            return False
    return n>1

def check(res):
    ans =0
    while res>0:
        ans+= res%10
        res= res//10
    return nto(ans)

if __name__ == '__main__':
    t = int(input())
    while t>0:
        a = input().split()
        a1 = int(a[0])
        a2 = int(a[1])
        res = math.gcd(a1,a2)
        if check(res): print("YES")
        else : print("NO")
        t-=1