import math


if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = input()
        res1 = 0
        res2 = 0
        for i in n:
            res1 += math.factorial(int(i))
        if res1 == int(n):
            print("Yes")
        else:
            print("No")