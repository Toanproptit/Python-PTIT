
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
        ans = s[len(s)-3:len(s)]
        ans = int(''.join(ans))

        ans1 = s[0:3]
        ans1 = int(''.join(ans1))
        if ngto(ans) and ngto(ans1):
            print("YES")
        else:
            print("NO")