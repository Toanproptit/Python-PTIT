def ngto(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def check(s):
    for i in range(len(s)):
        if (ngto(int(s[i])) == False and ngto(i)==True) or (ngto(int(s[i])) == True and ngto(i)==False):
            return False
    return True

if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        s = input()
        if check(s):
            print("YES")
        else:
            print("NO")