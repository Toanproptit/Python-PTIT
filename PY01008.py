if __name__ == '__main__':
    s = input().split()
    ans = ""
    for i in range(0,len(s)):
        for j in s[i]:
            if j.islower() :
                ans += j.upper() 
            else :
                ans += j
        ans += ' '
    print(ans)