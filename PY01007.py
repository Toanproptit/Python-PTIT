if __name__ == '__main__':
    t = int(input())
    for i in range(0,t):
        a = input().split()
        n , x, m = float(a[0]) , float(a[1]) , float(a[2])
        res = 0
        while n < m:
            if n*((1+x/100)**res)>=m : break
            res+=1
        print(res)