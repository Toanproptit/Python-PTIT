def ngto(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def check(s):
    res = 0
    for i in range(len(s)):
        res += int(s[i])
        if i % 2 ==0:
            if int(s[i]) %2 !=0:
                return False
        else:
            if int(s[i]) %2 !=1:
                return False
    return ngto(res)
      

if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        s = input()
        if check(s):
            print("YES")
        else:
            print("NO")