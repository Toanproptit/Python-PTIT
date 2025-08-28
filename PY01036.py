if __name__ == "__main__":
    t = int(input())
    for N in range(t):
        N = int(input())
        S = 0.0
        if N % 2 == 1:  # N lẻ
            for i in range(1, N+1, 2):
                S += 1/i
        else:           # N chẵn
            for i in range(2, N+1, 2):
                S += 1/i
        print(f"{S:.6f}")
