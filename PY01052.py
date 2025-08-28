def ngto(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = input()
        res = 0
        for i in n:
            res+=int(i)
        if ngto(res):
           print("YES")
        else:
           print("NO")