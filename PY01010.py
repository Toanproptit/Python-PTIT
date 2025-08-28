if __name__ == '__main__':
    t = int (input())
    for i in range(t):
        a = input()
        ans = a[0]+a[1]
        ans1 = a[len(a)-2]+a[len(a)-1]
        if ans == ans1: print("YES")
        else : print("NO")