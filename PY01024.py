
import math

def check(res):
    n = int(res) 
    tong =0
    while n>0:
        tong+=n%10
        n//=10
    if tong%10!=0: return False
    for i in range(1,len(res)):
        if abs(int(res[i])-int(res[i-1]))!=2: return False
    return True    

if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        s = input()
        if check(s): print("YES")
        else: print("NO")