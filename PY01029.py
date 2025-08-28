import math
if __name__ == "__main__":
    t = int(input())
    while t>0:
        t-=1
        s= input()
        s1 = s[::-1]
        if math.gcd(int(s),int(s1))==1: print("YES")
        else: print("NO")
        
        