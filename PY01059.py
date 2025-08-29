if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t -= 1
        s = input()
        total = 0
        tich = 1
        for i in range(len(s)):
            if int(i)%2==0:
                total += int(s[i])
                # print(i,end=' ')
            else:
                if(int(s[i]) != 0):
                    tich *= int(s[i])
        print(total,end=' ')
        if tich == 1:
            print(0)
        else:
            print(tich)
