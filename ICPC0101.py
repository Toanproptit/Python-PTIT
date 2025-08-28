if __name__ == '__main__':
    n = int(input())
    a = list(map(int,input().split()))
    
    stack = []
    
    for i in range(len(a)):
        if stack and (stack[-1]+a[i])%2==0:
            stack.pop()
        else:
            stack.append(a[i])
    print(len(stack))