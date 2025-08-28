
def ngto(s):
    for i in range(2,int(s**0.5)+1):
        if s%i==0:
            return 0
    return 1

def check(s):
    s1 = str(s)
    for i in s1:
        if i not in '2357':
            return 0
    if ngto(s)==0:
        return 0
    s2 = s1[::-1]
    if ngto(int(s2))==0:
        return 0
    res =0
    for i in s1:
        res+=int(i)
    if ngto(res)==0:
        return 0
    return 1


if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = int(input())
        if check(n):
            print("Yes")
        else:
            print("No")