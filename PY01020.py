if __name__ == "__main__":
    t = int(input())
    while t>0:
        t-=1
        s = input()
        if int(s[len(s)-1])==6 and int(s[len(s)-2])==8:
            print("YES")
        else : 
            print("NO")