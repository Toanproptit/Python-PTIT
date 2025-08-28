import math



def ngto(n):
    for i in range(2,int(math.sqrt(n))+1,1):
        if n%i==0:
            return False
    return n>1

if __name__ == '__main__':

    t = int(input())
    for i in range(0,t):
        a = int(input())
        dem = 0
        for i in range(1,a):
            if math.gcd(i,a)==1:dem+=1
        if ngto(dem):
            print("YES")
        else : 
            print("NO")