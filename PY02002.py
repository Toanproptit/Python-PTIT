a = [] *93

def fibo():
    a.append(0)
    a.append(1)
    for i in range(2, 93):
        a.append(a[i-1] + a[i-2])

if __name__ == '__main__':
    t = int(input())
    fibo()
    while t > 0:
        t -= 1
        a1 , b = map(int, input().split())
        for i in range(a1, b+1):
            print(a[i], end=' ')
        print()