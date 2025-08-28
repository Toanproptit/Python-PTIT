

if __name__ == '__main__':
    a = list(map(int,input()))
    dem4 , dem7 = 0,0
    for i in a:
        if i == 4:dem4+=1
        elif i == 7: dem7+=1
    res = dem4+dem7
    if res ==4 or res ==7:print("YES")
    else: print("NO")