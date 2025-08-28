import math

if __name__ == "__main__":
    s = input().split()
    n =int(s[0])
    k = int(s[1])
    
    for i in range(n,k+1):
        for j in range(i+1,k+1):
            for k in range(j+1,k+1):
                if math.gcd(i,j)==1 and math.gcd(i,k)==1 and math.gcd(j,k)==1:
                    print("("+str(i)+", "+str(j)+", "+str(k)+")")