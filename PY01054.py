
if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        n = input()
        res = 1
        for i in n:
            if int(i)!=0:
                res*=int(i) 
        print(res)