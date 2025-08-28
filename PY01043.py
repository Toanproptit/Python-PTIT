a=[]
b=['0','2','4','6','8']

def Try(s):
    k = s + s[::-1]
    global a
    a+=[int(k)]
    if len(s)<3:
        for i in b:
            Try(s+i)
            

for i in range(1,5):
    Try(b[i])


a.sort()
# print(a)

if __name__ == '__main__':
    
    t = int(input())
    while t > 0:
        t -= 1
        s = int(input())
        for i in a:
            if i>=s:
                break
            print(i,end=" ")
        print()
