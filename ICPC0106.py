

def thapphan(s):
    s = s[::-1]
    res=0
    for i in range(len(s)):
        if int(s[i])==1:
            res += 2**i
    return res

def tuphan(s):
    while len(s)%2!=0:
        s= '0'+s
    group = []
    for i in range(0,len(s),2):
        group.append(s[i:i+2])
    ans = ''
    for g in group:
        ans+=str(thapphan(g))  
    print(ans)

def batphan(s):
    while len(s)%3!=0:
        s= '0'+s
    group = []
    for i in range(0,len(s),3):
        group.append(s[i:i+3])
    ans = ''
    for g in group:
        ans+=str(thapphan(g))
    print(ans)


def thapluc(s):
    while len(s)%4!=0:
        s= '0'+s
    group = []
    for i in range(0,len(s),4):
        group.append(s[i:i+4])
    ans = ''
    for g in group:
        val = thapphan(g)
        if val<10:
            ans+=str(val)
        else:
            ans+= chr(val-10+ord('A'))
    print(ans)


if __name__ == '__main__':
    t = int(input())
    while t>0:
        t-=1
        n = int(input())
        s = input()
        if n==2:
            print(s)
        elif n==8:
            batphan(s)
        elif n==16:
            thapluc(s)
        else:
            tuphan(s)

            