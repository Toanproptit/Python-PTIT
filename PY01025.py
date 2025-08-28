if __name__ == "__main__":
    s = input()
    ans = ""
    dem =0
    for i in s[::-1]:
        dem+=1
        ans+=i
        if dem==3 and i !=s[0]:
            ans += ","
            dem=0
    print(ans[::-1])