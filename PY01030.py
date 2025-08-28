import math

if __name__ == "__main__":
    s = input().split()
    n =int(s[0])
    k = int(s[1])
    dem =0
    for i in range((10**(k-1)),10**(k)):
        if math.gcd (i,n)==1:
            dem+=1
            print(i,end=" ")
            if(dem==10):
                print("\n")
                dem=0