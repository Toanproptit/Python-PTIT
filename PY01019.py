
import math
if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        ok =True
        s1 = input()
        s2 = s1[::-1]
        for i in range(1,len(s1)):
            if abs(ord(s1[i]) - ord(s1[i-1])) != abs(ord(s2[i]) - ord(s2[i-1])):
                print("NO")
                ok =False
                break
        if ok == True :
            print("YES")
