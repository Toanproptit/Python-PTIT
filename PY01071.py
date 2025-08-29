if __name__ == '__main__':
    
        
        s = input()
        dem = len(s)-1
        while s[dem] != '.':
            dem -= 1
        res=s[dem+1:len(s)]
        if res.lower() == "py":
            print("yes")
        else:
            print("no")