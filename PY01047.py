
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
        s = list(input())
        ans = s[len(s)-4:len(s)]
        ans = int(''.join(ans))
        if ngto(ans):
            print("YES")
        else:
            print("NO") 