if __name__ == '__main__':
    a =input()
    demt =0
    demh=0
    for i in range(len(a)):
        if a[i].islower(): demt+=1
        else : demh+=1
    if demt>=demh:
        ans = a.lower()
        print(ans)
    else : 
        ans = a.upper()
        print(ans)


