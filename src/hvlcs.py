import sys
import time


def solve(input_path):
    with open(input_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    k = int(lines[0])
    values = {}
    for i in range(1, k + 1):
        parts = lines[i].split()
        values[parts[0]] = int(parts[1])

    A = lines[k + 1]
    B = lines[k + 2]

    n = len(A)
    m = len(B)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + values.get(A[i - 1], 0)
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    subseq = []
    i, j = n, m
    while i > 0 and j > 0:
        if A[i - 1] == B[j - 1]:
            subseq.append(A[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    subseq.reverse()

    return dp[n][m], ''.join(subseq)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 src/hvlcs.py <input_file>")
        sys.exit(1)

    input_path = sys.argv[1]

    start = time.time()
    max_val, subsequence = solve(input_path)
    elapsed = time.time() - start

    print(max_val)
    print(subsequence)

    sys.stderr.write(f"Time: {elapsed:.6f}s\n")


if __name__ == '__main__':
    main()
