if __name__ == '__main__':
    t = int(input())
    res = 0
    m = {"-1"}
    while t > 0:
        t -= 1
        n = input()
        m.add(n)
    print(len(m)-1)
