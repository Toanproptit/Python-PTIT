
def phantich(s):
    res =0
    for i in range(2,int(s**0.5)+1):
        while s%i==0:
            res+=i
            s//=i
    if s>1:
        res+=s
    return res


if __name__ == '__main__':
    t = int(input())
    res = 0
    while t > 0:
        t -= 1
        s = int(input())
        res += phantich(s)
        # print(res, end=' ')
    print(res)