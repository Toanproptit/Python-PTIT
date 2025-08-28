


if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        m, n = map(int,input().split())
        a=[int(x) for x in input().split()]
        ans = a[n:m] + a[0:n]
        for i in ans:
            print(i,end=' ')
        print()