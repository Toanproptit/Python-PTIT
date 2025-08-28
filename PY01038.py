if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        s = int(input())
        dem =0
        while dem <=1000:
            if s%7==0:
                print(s)
                break
            s1  = int(str(s)[::-1])
            s +=s1
            dem +=1
        if dem>1000 :print(-1)