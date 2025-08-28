
def checktn(res):
    a = str(res)
    a = list(a)
    b = [0]*10
    if a != a[::-1]:
        return False
    dem =0
    for i in range(len(a)):
        chuso = int(a[i])
        b[chuso] +=1
        if chuso !=0 and chuso !=2 and chuso !=4 and chuso !=6 and chuso !=8:
            return False
    if len(a)%2==1 :
        return False
    return True
if __name__ == '__main__':
    t = int(input())
    res=[]
    for i in range(2,1000001):
        if checktn(i):
            res.append(i)
    while t > 0:
        n = int(input())
        for i in res:
            if i >= n:
                break
            print(i, end = ' ')
        print()
        t -= 1
        
        