if __name__ == '__main__':
    t = int(input())
    while t > 0:
        t-=1
        m,n = input().split()
        
        Max = max(m, n)
        Min = min(m, n)

        a2 = input().strip() 

        if(a2.count(' ')) : a2, a3 = a2.split()
        else : a3 = input()

        min_sum = int(a2.replace(Max, Min)) + int(a3.replace(Max, Min))
        max_sum = int(a2.replace(Min, Max)) + int(a3.replace(Min, Max))
        print(min_sum, max_sum,sep=" ")